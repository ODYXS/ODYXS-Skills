#!/usr/bin/env python3
"""Load each URL across viewports, themes and locales; report layout, error and contrast failures."""
import argparse
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

VIEWPORTS = {"desktop": (1440, 900), "tablet": (768, 1024), "phone": (390, 844)}

CHECKS = r"""() => {
  const out = [];
  let unchecked = 0;
  const root = document.documentElement;
  if (root.scrollWidth > window.innerWidth) out.push(`overflow: page is ${root.scrollWidth}px in ${window.innerWidth}px`);
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : el.classList.length ? '.' + el.classList[0] : '');
  const visible = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && +s.opacity > 0; };
  const canvas = document.createElement('canvas').getContext('2d');
  for (const el of document.querySelectorAll('input,button,select,[role=tab],.badge,.pill')) {
    if (!visible(el)) continue;
    if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0) out.push(`clipped: ${name(el)}`);
    if (el.placeholder && !el.value) {
      const s = getComputedStyle(el);
      canvas.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
      const room = el.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight);
      if (canvas.measureText(el.placeholder).width > room + 1) out.push(`clipped placeholder: ${name(el)}`);
    }
  }
  const rgba = c => { const m = c.match(/^rgba?\(([^)]+)\)$/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const over = (top, under) => [0, 1, 2].map(i => top[i] * top[3] + under[i] * (1 - top[3]));
  const lum = c => { const [r, g, b] = c.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const background = el => {
    const layers = [];
    for (let n = el; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none') return null;
      const c = rgba(s.backgroundColor);
      if (!c) return null;
      if (c[3] > 0) layers.push(c);
      if (c[3] === 1) break;
    }
    const scheme = getComputedStyle(root).colorScheme;
    let base = scheme.includes('dark') && matchMedia('(prefers-color-scheme: dark)').matches ? [18, 18, 18] : [255, 255, 255];
    for (const layer of layers.reverse()) base = over(layer, base);
    return base;
  };
  const seen = new Set();
  for (const el of document.body.querySelectorAll('*')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || !visible(el)) continue;
    if (el.closest('[disabled],[aria-hidden=true],script,style')) continue;
    const s = getComputedStyle(el), fg = rgba(s.color), bg = background(el);
    if (!fg || !bg) { unchecked++; continue; }
    const a = lum(over(fg, bg)), b = lum(bg);
    const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    const size = parseFloat(s.fontSize), need = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700) ? 3 : 4.5;
    if (ratio < need && !seen.has(name(el))) { seen.add(name(el)); out.push(`contrast ${ratio.toFixed(2)} < ${need}: ${name(el)}`); }
  }
  return { failures: out, unchecked };
}"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--themes", default="light,dark")
    ap.add_argument("--locales", default="en-US")
    ap.add_argument("--init", default="", help="JS run before page scripts; {theme} and {locale} are replaced")
    ap.add_argument("--out", default="qa-shots")
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    failed = 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for url in args.urls:
            for vp, (w, h) in VIEWPORTS.items():
                for theme in args.themes.split(","):
                    for locale in args.locales.split(","):
                        ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=theme, locale=locale)
                        if args.init:
                            ctx.add_init_script(args.init.replace("{theme}", theme).replace("{locale}", locale))
                        page = ctx.new_page()
                        errors = []
                        page.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text[:200]}"))
                        page.on("pageerror", lambda e: errors.append(f"page error: {str(e)[:200]}"))
                        page.on("response", lambda r: r.status >= 400 and errors.append(f"HTTP {r.status}: {r.url}"))
                        page.on("requestfailed", lambda r: errors.append(f"request failed: {r.url}"))
                        unchecked = 0
                        try:
                            page.goto(url, wait_until="load")
                            page.wait_for_timeout(1500)
                            found = page.evaluate(CHECKS)
                            errors += found["failures"]
                            unchecked = found["unchecked"]
                        except Exception as e:
                            errors.append(f"load: {str(e)[:200]}")
                        state = f"{url} | {vp} | {theme} | {locale}"
                        if errors:
                            failed += 1
                            out.mkdir(parents=True, exist_ok=True)
                            shot = out / (re.sub(r"[^\w-]+", "_", state).strip("_") + ".png")
                            page.screenshot(path=str(shot), full_page=True)
                            print(f"FAIL {state} (unchecked text: {unchecked}) -> {shot}")
                            for line in dict.fromkeys(errors):
                                print(f"     {line}")
                        else:
                            print(f"PASS {state} (unchecked text: {unchecked})")
                        ctx.close()
        browser.close()
    print(f"{failed} failing state(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
