#!/usr/bin/env python3
"""Hit-test floating UI: can each clickable element really be clicked, is the last content clear of fixed bottom
controls (first paint and scroll end), does a sheet open at its top, does an ancestor break position: fixed, and
(with --src) which z-index literals sit outside the tokens. Exit code 1 on any failure.

Viewports, states and browser setup come from ../../viewport-qa/scripts/viewport_qa.py. No server is started.
Usage: python hit_test.py URL [URL ...] [--states states.json] [--short-phone] [--src DIR]
"""
import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "odyxs-viewport-qa" / "scripts"))
import viewport_qa as vq  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

FIXES = {
    "covered": "remove or lower the layer on top, or move the floating element",
    "clearance": "reserve bottom room: bar height + offset + gap + env(safe-area-inset-bottom)",
    "fixed": "mount the fixed element on body, or drop that property on the ancestor",
    "sheet": "set the sheet's scrollTop to 0 when it opens",
}

# clickable = a control, or the outermost element that shows a pointer cursor (a clickable row)
HITS = "() => {" + vq.HELPERS + r"""
  const root = document.documentElement;
  const modal = [...document.querySelectorAll('dialog:modal,[aria-modal=true]')].filter(shown).pop();
  const pointer = el => getComputedStyle(el).cursor === 'pointer' && getComputedStyle(el.parentElement).cursor !== 'pointer';
  const out = [];
  for (const el of (modal || document.body).querySelectorAll('*')) {
    if (!(el.matches(CONTROLS) || pointer(el))) continue;
    if (el.closest('[inert],[aria-hidden=true]')) continue;
    if (!shown(el) || getComputedStyle(el).pointerEvents === 'none' || el.matches(':disabled')) continue;
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    for (const r of el.getClientRects()) {
      let l = Math.max(r.left, 0), t = Math.max(r.top, 0), rt = Math.min(r.right, root.clientWidth), b = Math.min(r.bottom, innerHeight);
      for (let n = el.parentElement; n && n !== document.body && n !== root; n = n.parentElement) {
        const s = getComputedStyle(n);
        if (s.overflowX !== 'visible' || s.overflowY !== 'visible') {
          const c = n.getBoundingClientRect();
          l = Math.max(l, c.left); t = Math.max(t, c.top); rt = Math.min(rt, c.right); b = Math.min(b, c.bottom);
        }
        if (s.position === 'fixed') break;
      }
      const w = rt - l, h = b - t;
      if (w < 6 || h < 6) continue;
      const radius = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, r.width / 2, r.height / 2);
      const i = Math.min(Math.max(2, radius * 0.3 + 1), w / 3, h / 3);
      const points = [['centre', l + w / 2, t + h / 2], ['left', l + i, t + h / 2], ['right', rt - i, t + h / 2], ['top', l + w / 2, t + i], ['bottom', l + w / 2, b - i]];
      const blocked = [];
      let cover = null;
      for (const [where, x, y] of points) {
        // a point outside the rounded outline (a pill cut by the screen edge) is not part of the element
        const dx = Math.max(r.left + radius - x, x - r.right + radius, 0), dy = Math.max(r.top + radius - y, y - r.bottom + radius, 0);
        if (dx * dx + dy * dy > Math.max(radius - 1, 0) ** 2) continue;
        const hit = document.elementFromPoint(x, y);
        if (!hit || el.contains(hit) || underPopup(hit, el) || [...(el.labels || [])].some(lb => lb.contains(hit))) continue;
        blocked.push(where);
        cover = cover || hit;
      }
      if (cover) {
        out.push({ kind: 'covered', element: `${name(el)} "${norm(el.getAttribute('aria-label') || el.textContent).slice(0, 32)}"`,
          problem: `click goes to ${name(cover)}`, measure: `${blocked.length}/5 points (${blocked.join(', ')}), ${Math.round(w)}x${Math.round(h)}px` });
        break;
      }
    }
  }
  return out;
}"""

# gap between each fixed bottom control and the content above it, on the current screen
CLEARANCE = "([atEnd]) => {" + vq.HELPERS + r"""
  const vw = document.documentElement.clientWidth, vh = innerHeight, box = scroller();
  if (document.querySelector('dialog:modal,[aria-modal=true]')) return [];
  const floating = n => { for (; n && n !== document.body; n = n.parentElement)
    if (/^(fixed|sticky)$/.test(getComputedStyle(n).position)) return n; return null; };
  const bars = [...document.querySelectorAll('body *')].filter(e => {
    if (getComputedStyle(e).position !== 'fixed' || !shown(e) || getComputedStyle(e).pointerEvents === 'none' || popups.some(p => p.contains(e))) return false;
    const r = e.getBoundingClientRect();
    return r.height > 1 && r.height < vh / 2 && r.top > vh / 2 && r.top < vh && (e.matches(CONTROLS) || e.querySelector(CONTROLS));
  });
  const content = [];
  for (const el of document.body.querySelectorAll('*')) {
    const texts = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    if (!(el.matches(CONTROLS + ',img,canvas,svg') || texts.length) || el.closest('script,style,option,[inert],[aria-hidden=true],svg *') || !shown(el) || floating(el)) continue;
    const rects = el.matches(CONTROLS + ',img,canvas,svg') ? [...el.getClientRects()]
      : texts.flatMap(n => { const g = document.createRange(); g.selectNodeContents(n); return [...g.getClientRects()]; });
    for (const r of rects) {
      let l = Math.max(r.left, 0), t = Math.max(r.top, 0), rt = Math.min(r.right, vw), b = Math.min(r.bottom, vh);
      for (let n = el.parentElement; n && n !== document.body; n = n.parentElement) {
        const s = getComputedStyle(n);
        if (s.overflowX !== 'visible' || s.overflowY !== 'visible') {
          const c = n.getBoundingClientRect();
          l = Math.max(l, c.left); t = Math.max(t, c.top); rt = Math.min(rt, c.right); b = Math.min(b, c.bottom);
        }
      }
      if (rt - l >= 6 && b - t >= 6) content.push({ el, l, t, rt, b });
    }
  }
  const out = [];
  for (const bar of bars) {
    const c = bar.getBoundingClientRect();
    const above = content.filter(x => x.rt > c.left + 1 && x.l < c.right - 1);
    if (!above.length) continue;
    const last = above.reduce((a, x) => x.b > a.b ? x : a);
    const gap = Math.round(c.top - last.b);
    if (gap >= 0) continue;
    // the cookie surface, not the round button that reopens it
    const consent = !bar.matches(CONTROLS) && (/cookie|consent/i.test(`${bar.id} ${bar.getAttribute('class')} ${bar.getAttribute('aria-label')}`)
      || !!bar.querySelector('[aria-label*=ookie i]'));
    // at first paint, content that scrolling can still free is only a note; a cookie bar gets no such allowance
    const free = !atEnd && !consent && box.scrollHeight - box.clientHeight - box.scrollTop >= -gap - 1;
    out.push({ kind: 'clearance', note: free, element: `${name(last.el)} "${norm(last.el.textContent).slice(0, 32)}"`,
      problem: `behind ${name(bar)} at ${atEnd ? 'scroll end' : 'first paint'}${free ? ' (scrolling frees it)' : ''}`, measure: `gap ${gap}px` });
  }
  return out;
}"""

FIXED_ANCESTORS = "() => {" + vq.HELPERS + r"""
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    if (getComputedStyle(el).position !== 'fixed' || !shown(el)) continue;
    for (let n = el.parentElement; n && n !== document.documentElement; n = n.parentElement) {
      const s = getComputedStyle(n);
      const bad = ['transform', 'filter', 'perspective', 'backdropFilter'].filter(p => s[p] && s[p] !== 'none');
      if (/paint|layout|strict|content/.test(s.contain)) bad.push('contain');
      if (/transform|filter|perspective/.test(s.willChange)) bad.push('will-change');
      if (bad.length) { out.push({ kind: 'fixed', element: name(el), problem: `position: fixed is relative to ${name(n)}`, measure: bad.join(', ') }); break; }
    }
  }
  return out;
}"""

SHEET_TOP = "() => {" + vq.HELPERS + r"""
  const out = [];
  for (const sheet of [...document.querySelectorAll('dialog[open],[role=dialog]')].filter(shown))
    for (const el of [sheet, ...sheet.querySelectorAll('*')])
      if (el.scrollTop > 1) out.push({ kind: 'sheet', element: name(el), problem: 'sheet did not open at its top', measure: `scrollTop ${Math.round(el.scrollTop)}px` });
  return out;
}"""

LITERAL = re.compile(r"(?<!-)\b(?:z-index|zIndex)\s*:\s*['\"]?(-?\d{2,})")


def z_literals(src):
    """(file:line, value) for each z-index number of two digits or more; token definitions (--z-*) do not match."""
    out = []
    for path in sorted(pathlib.Path(src).rglob("*")):
        if path.suffix not in (".css", ".ts", ".tsx", ".js", ".jsx", ".html") or {"node_modules", "dist"} & set(path.parts):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            out += [(f"{path}:{number}", value) for value in LITERAL.findall(line)]
    return out


def test_state(page, state):
    found = page.evaluate(CLEARANCE, [False]) + page.evaluate(FIXED_ANCESTORS)
    if state["steps"] and not any(kind == "scroll-bottom" for kind, _ in state["steps"]):
        found += page.evaluate(SHEET_TOP)
    shot = page.screenshot()
    page.evaluate(vq.SCROLL_BOTTOM)
    page.wait_for_timeout(300)
    found += page.evaluate(CLEARANCE, [True])
    page.evaluate(vq.SCROLL_TOP)
    found += page.evaluate(HITS)
    return found, shot


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--viewports", default=vq.VIEWPORTS, help="comma-separated WxH list")
    ap.add_argument("--short-phone", action="store_true", help=f"add {vq.SHORT_PHONE}")
    ap.add_argument("--themes", default="light", help="geometry rarely depends on the theme")
    ap.add_argument("--locales", default="en-US")
    ap.add_argument("--init", default="", help="JS run before page scripts; {theme} and {locale} are replaced")
    ap.add_argument("--states", help="same JSON file as viewport_qa.py")
    ap.add_argument("--src", help="source folder to scan for z-index literals (reported, not failed)")
    ap.add_argument("--out", default="hit-shots")
    args = ap.parse_args()
    viewports = args.viewports.split(",") + ([vq.SHORT_PHONE] if args.short_phone else [])
    out = pathlib.Path(args.out)
    failed = 0

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for url in args.urls:
            for state in vq.load_states(args.states):
                for viewport in viewports:
                    for theme in args.themes.split(","):
                        for locale in args.locales.split(","):
                            ctx, page, errors = vq.open_state(browser, args, url, viewport, theme, locale, state)
                            label = " | ".join((url, state["name"], viewport, theme, locale))
                            found, shot = [], None
                            try:
                                found, shot = test_state(page, state)
                            except Exception as e:
                                found = [{"element": "page", "problem": "checks did not run", "measure": str(e).splitlines()[0][:200]}]
                            # network and console errors belong to viewport_qa.py
                            found += [{"element": "page", "problem": "state not reached", "measure": e} for e in errors if e.startswith("state not reached")]
                            bad = [f for f in found if not f.get("note")]
                            failed += bool(bad)
                            print(f"{'FAIL' if bad else 'PASS'} {label}")
                            if found:
                                print("     element | problem | measure | fix")
                            for f in found:
                                fix = FIXES.get(f.get("kind"), "")
                                print(f"     {'note: ' if f.get('note') else ''}{f['element']} | {f['problem']} | {f['measure']} | {fix}")
                            if bad and shot:
                                out.mkdir(parents=True, exist_ok=True)
                                path = out / (vq.slug(label) + ".png")
                                path.write_bytes(shot)
                                print(f"     screenshot {path}")
                            ctx.close()
        browser.close()

    if args.src:
        literals = z_literals(args.src)
        print(f"\nz-index literals outside tokens: {len(literals)}")
        for where, value in literals:
            print(f"     {where} | {value}")
    print(f"{failed} failing state(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
