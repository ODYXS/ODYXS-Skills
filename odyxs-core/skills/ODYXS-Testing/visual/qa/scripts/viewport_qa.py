#!/usr/bin/env python3
"""Load each URL across viewports, themes, locales and states; report layout, error, contrast, occlusion
and (with --parity) phone-vs-PC failures. Exit code 1 on any failure.

Usage: python viewport_qa.py URL [URL ...] [--states states.json] [--parity]
"""
import argparse
import base64
import json
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

VIEWPORTS = "360x800,390x844,768x1024,820x1180,1280x800,1440x900"
SHORT_PHONE = "360x740"
PC, PHONES = "1440x900", ("360x800", "390x844")
MAX_CROPS = 8
STEP_KINDS = ("click", "press", "hash", "scroll-bottom", "fresh")

CHECKS = r"""() => {
  const out = [];
  let unchecked = 0;
  const root = document.documentElement;
  if (root.scrollWidth > window.innerWidth) out.push(`overflow: page is ${root.scrollWidth}px in ${window.innerWidth}px`);
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : el.classList.length ? '.' + el.classList[0] : '');
  const visible = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && +s.opacity > 0; };
  const canvas = document.createElement('canvas').getContext('2d');
  // scrollWidth also counts hidden tooltips and enlarged hit areas (absolute boxes): only in-flow content can be clipped
  const spills = el => {
    if (el.matches('input,select')) return true;
    const box = el.getBoundingClientRect(), rects = [];
    const walk = node => { for (const c of node.childNodes) {
      if (c.nodeType === 3 && c.textContent.trim()) { const r = document.createRange(); r.selectNodeContents(c); rects.push(...r.getClientRects()); }
      else if (c.nodeType === 1 && !/absolute|fixed/.test(getComputedStyle(c).position)) { rects.push(c.getBoundingClientRect()); walk(c); }
    } };
    walk(el);
    return rects.some(r => r.width && (r.right > box.right + 1 || r.left < box.left - 1));
  };
  for (const el of document.querySelectorAll('input,button,select,[role=tab],.badge,.pill')) {
    if (!visible(el)) continue;
    if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0 && spills(el)) out.push(`clipped: ${name(el)}`);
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

# shared by the page scripts below
HELPERS = r"""
  const CONTROLS = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=radio],[role=switch],[role=option],[role=menuitem]';
  const norm = t => (t || '').replace(/\s+/g, ' ').trim();
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : el.classList.length ? '.' + el.classList[0] : '');
  const shown = el => {
    for (let n = el; n && n !== document.documentElement; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false;
      if (s.position === 'absolute' && n.offsetWidth <= 1 && n.offsetHeight <= 1) return false;
    }
    return true;
  };
  // an open popup (menu, tray) covers the page on purpose: what it hides from outside is not a finding
  const popups = [...document.querySelectorAll('[aria-expanded=true][aria-controls]')]
    .map(t => document.getElementById(t.getAttribute('aria-controls'))).filter(p => p && /fixed|absolute/.test(getComputedStyle(p).position));
  const underPopup = (cover, el) => popups.some(p => p.contains(cover) && !p.contains(el));
  // the document, or in an app shell the largest scrolling box
  const scroller = () => {
    const doc = document.scrollingElement;
    if (doc.scrollHeight > doc.clientHeight + 1) return doc;
    const inner = [...document.querySelectorAll('body *')].filter(e => e.scrollHeight > e.clientHeight + 1
      && /auto|scroll/.test(getComputedStyle(e).overflowY) && shown(e));
    return inner.sort((a, b) => b.clientWidth * b.clientHeight - a.clientWidth * a.clientHeight)[0] || doc;
  };
"""

OCCLUSION = "() => {" + HELPERS + r"""
  const root = document.documentElement, vw = root.clientWidth, vh = innerHeight, box = scroller();
  const layer = n => { for (; n && n !== document.body && n !== root; n = n.parentElement)
    if (/^(fixed|sticky)$/.test(getComputedStyle(n).position)) return n; return null; };
  const stretched = (link, x, y) => { const r = link.getBoundingClientRect(); return x < r.left || x > r.right || y < r.top || y > r.bottom; };
  // the cookie surface, not the round button that reopens it
  const consent = n => !n.matches(CONTROLS) && /cookie|consent/i.test(`${n.id} ${n.getAttribute('class')} ${n.getAttribute('aria-label')}`);
  const modal = [...document.querySelectorAll('dialog:modal,[aria-modal=true]')].filter(shown).pop();
  const out = [];
  for (const el of (modal || document.body).querySelectorAll('*')) {
    const texts = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    const control = el.matches(CONTROLS);
    if (!control && !texts.length) continue;
    if (el.closest('script,style,option,[inert],[aria-hidden=true]') || !shown(el) || getComputedStyle(el).pointerEvents === 'none') continue;
    const rects = control ? [...el.getClientRects()] : texts.flatMap(n => { const r = document.createRange(); r.selectNodeContents(n); return [...r.getClientRects()]; });
    for (const r of rects) {
      // only the part on screen and inside its scrolling or clipping ancestors can be hit
      let l = Math.max(r.left, 0), t = Math.max(r.top, 0), rt = Math.min(r.right, vw), b = Math.min(r.bottom, vh);
      for (let n = el; n && n !== document.body && n !== root; n = n.parentElement) {
        const s = getComputedStyle(n);
        if (s.position === 'fixed') break;
        if ((n !== el || !control) && (s.overflowX !== 'visible' || s.overflowY !== 'visible')) {
          const c = n.getBoundingClientRect();
          l = Math.max(l, c.left); t = Math.max(t, c.top); rt = Math.min(rt, c.right); b = Math.min(b, c.bottom);
        }
      }
      const w = rt - l, h = b - t;
      if (w < 6 || h < 6) continue;
      // inset far enough to stay inside rounded corners
      const radius = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, r.width / 2, r.height / 2);
      const ix = Math.min(Math.max(2, radius * 0.3 + 1), w / 3);
      // a text box is taller than a tight line, so its corners reach into the next line
      const overlap = h - parseFloat(getComputedStyle(el).lineHeight) + 1 || 0;
      const iy = Math.min(Math.max(2, radius * 0.3 + 1, control ? 0 : Math.max(h * 0.2, overlap)), h / 3);
      let cover = null;
      for (const [x, y] of [[l + w / 2, t + h / 2], [l + ix, t + iy], [rt - ix, t + iy], [l + ix, b - iy], [rt - ix, b - iy]]) {
        // a point outside the rounded outline (a pill cut by the screen edge) is not part of the element
        const dx = Math.max(r.left + radius - x, x - r.right + radius, 0), dy = Math.max(r.top + radius - y, y - r.bottom + radius, 0);
        if (dx * dx + dy * dy > Math.max(radius - 1, 0) ** 2) continue;
        const hit = document.elementFromPoint(x, y);
        if (!hit || el.contains(hit) || [...(el.labels || [])].some(lb => lb.contains(hit))) continue;
        if (underPopup(hit, el)) continue;
        // text cut by its own rounded, clipping link (an ellipsis): the point lands behind the link, nothing covers it
        const own = el.closest(CONTROLS);
        if (!control && own && hit.contains(own) && getComputedStyle(own).overflow !== 'visible') continue;
        const target = hit.closest(CONTROLS);
        // an invisible hit layer of the same control: the click still arrives
        if (target && target === el.closest(CONTROLS)) continue;
        // a stretched link (its ::after covers the card) over the card's own text
        if (!control && target && target.offsetParent?.contains(el) && stretched(target, x, y)) continue;
        const bar = layer(hit);
        if (bar && !bar.contains(el) && !layer(el) && !consent(bar)) {
          // page content passing under a bar is fine when scrolling can still free it
          const c = bar.getBoundingClientRect();
          if (c.top > vh / 2 && box.scrollHeight - box.clientHeight - box.scrollTop >= r.bottom - c.top - 1) continue;
          if (c.bottom < vh / 2 && box.scrollTop >= c.bottom - r.top - 1) continue;
        }
        cover = bar || hit;
        break;
      }
      if (cover) {
        const label = norm(el.getAttribute('aria-label') || el.textContent).slice(0, 32);
        out.push(`occluded: ${name(el)} "${label}" covered by ${name(cover)}`);
        break;
      }
    }
  }
  return out;
}"""

SCROLL_STEP = "() => {" + HELPERS + r"""
  const box = scroller(), before = box.scrollTop;
  box.scrollTo({ top: before + innerHeight * 0.8, behavior: 'instant' });
  return box.scrollTop > before + 1;
}"""

SCROLL_BOTTOM = "() => {" + HELPERS + r"""
  const box = scroller();
  box.scrollTo({ top: box.scrollHeight, behavior: 'instant' });
}"""

SCROLL_TOP = "() => {" + HELPERS + "scroller().scrollTo({ top: 0, behavior: 'instant' }); }"

INVENTORY = "() => {" + HELPERS + r"""
  const at = el => { const r = el.getBoundingClientRect(); return [r.left + scrollX, r.top + scrollY, r.width, r.height]; };
  const inDoc = el => shown(el) && el.getBoundingClientRect().width > 1 && el.getBoundingClientRect().height > 1;
  const texts = [], controls = [], grids = [], ellipsis = [], orphans = [], seen = {};
  const canvas = document.createElement('canvas').getContext('2d');
  let label = '';
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('script,style,noscript,svg,[aria-hidden=true]')) continue;
    const s = getComputedStyle(el);
    // grids keep their DOM position as identity, so count them before the visibility test
    let key = null;
    if (/grid|flex/.test(s.display) && el.children.length >= 3) {
      const sig = name(el) + '.' + [...el.classList].join('.');
      key = `${sig} #${seen[sig] = (seen[sig] || 0) + 1}`;
    }
    if (!inDoc(el)) continue;
    if (key && (s.display.includes('grid') || !s.flexDirection.startsWith('column'))) {
      const rows = [];
      for (const c of [...el.children].filter(c => inDoc(c) && !/absolute|fixed/.test(getComputedStyle(c).position))) {
        const r = c.getBoundingClientRect(), row = rows.find(x => Math.abs(x.top - r.top) < r.height / 2);
        if (row) row.n++; else rows.push({ top: r.top, n: 1 });
      }
      grids.push({ key, cols: Math.max(0, ...rows.map(r => r.n)), items: rows.reduce((a, r) => a + r.n, 0), box: at(el) });
    }
    if (el.matches(CONTROLS)) {
      const text = norm(el.getAttribute('aria-label') || el.innerText || el.getAttribute('placeholder') || el.getAttribute('title')
        || el.querySelector('img[alt]')?.alt || el.labels?.[0]?.innerText);
      if (text) controls.push({ text, box: at(el) });
    }
    const nodes = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    if (!nodes.length || el.tagName === 'OPTION') continue;
    for (const n of nodes) {
      const text = norm(n.textContent);
      texts.push({ text, label, box: at(el) });
      if (!/\d/.test(text)) label = text;
    }
    if (s.textOverflow === 'ellipsis' && el.scrollWidth > el.clientWidth + 1) {
      canvas.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
      const limit = el.getBoundingClientRect().right - parseFloat(s.paddingRight) - canvas.measureText('\u2026').width;
      let prev = '';
      cut: for (const n of nodes) for (let i = 0; i < n.length; i++) {
        const r = document.createRange();
        r.setStart(n, i); r.setEnd(n, i + 1);
        if (r.getBoundingClientRect().right > limit) {
          if (/[\p{L}\p{N}]/u.test(prev) && /[\p{L}\p{N}]/u.test(n.data[i])) ellipsis.push({ text: norm(el.textContent), box: at(el) });
          break cut;
        }
        prev = n.data[i];
      }
    }
    if (!s.display.startsWith('inline')) {
      const words = [], walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let n = walk.nextNode(); n; n = walk.nextNode()) for (const m of n.data.matchAll(/\S+/g)) {
        const r = document.createRange();
        r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const b = r.getBoundingClientRect();
        if (b.width) words.push({ w: m[0], mid: b.top + b.height / 2, h: b.height });
      }
      const last = words[words.length - 1];
      if (words.length >= 4 && last.w.length <= 8 && last.mid - words[0].mid > last.h / 2 && last.mid - words[words.length - 2].mid > last.h / 2)
        orphans.push({ text: norm(el.textContent), word: last.w, box: at(el) });
    }
  }
  return { texts, controls, grids, ellipsis, orphans };
}"""


def size(text):
    w, h = text.lower().split("x")
    return int(w), int(h)


def slug(text):
    return re.sub(r"[^\w-]+", "_", text).strip("_")[:150]


def load_states(path):
    """[{"name": ..., "steps": [{"click": sel}, {"press": key}, {"hash": "#x"}, "scroll-bottom", "fresh"]}]"""
    states = [{"name": "loaded", "steps": []}]
    for state in json.loads(pathlib.Path(path).read_text(encoding="utf-8")) if path else []:
        steps = [(s, True) if isinstance(s, str) else next(iter(s.items())) for s in state["steps"]]
        for kind, _ in steps:
            if kind not in STEP_KINDS:
                raise SystemExit(f"unknown step '{kind}' in state '{state['name']}' (use {', '.join(STEP_KINDS)})")
        states.append({"name": state["name"], "steps": steps})
    return states


def open_state(browser, args, url, viewport, theme, locale, state):
    """New context and page brought to the state. Returns (context, page, errors); errors keeps filling."""
    w, h = size(viewport)
    ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=theme, locale=locale)
    if args.init and not any(kind == "fresh" for kind, _ in state["steps"]):
        ctx.add_init_script(args.init.replace("{theme}", theme).replace("{locale}", locale))
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text[:200]}"))
    page.on("pageerror", lambda e: errors.append(f"page error: {str(e)[:200]}"))
    page.on("response", lambda r: r.status >= 400 and errors.append(f"HTTP {r.status}: {r.url}"))
    page.on("requestfailed", lambda r: errors.append(f"request failed: {r.url}"))
    try:
        page.goto(url, wait_until="load")
        page.wait_for_timeout(1500)
        for kind, value in state["steps"]:
            if kind == "click":
                page.click(value, timeout=5000)
            elif kind == "press":
                page.keyboard.press(value)
            elif kind == "hash":
                page.evaluate("h => { location.hash = h; }", value)
            elif kind == "scroll-bottom":
                page.evaluate(SCROLL_BOTTOM)
            if kind != "fresh":
                page.wait_for_timeout(500)
    except Exception as e:
        errors.append(f"state not reached: {str(e).splitlines()[0][:200]}")
    return ctx, page, errors


def occlusion(page):
    """Hit-test the current screen, then every screen below it down to the bottom."""
    found = dict.fromkeys(page.evaluate(OCCLUSION))
    for _ in range(60):
        if not page.evaluate(SCROLL_STEP):
            break
        page.wait_for_timeout(150)
        found.update(dict.fromkeys(page.evaluate(OCCLUSION)))
    return list(found)


def lost(pc, phone):
    """(message, pc box) for PC texts and controls the phone does not show."""
    def has(hay, text):
        return re.search(rf"(?<!\w){re.escape(text.casefold())}(?!\w)", hay)

    names = " | ".join(c["text"] for c in phone["controls"]).casefold()
    everything = " ".join(t["text"] for t in phone["texts"]).casefold() + " | " + names
    out = []
    for c in pc["controls"]:
        if not has(names, c["text"]):
            out.append((f"control lost on phone: \"{c['text'][:60]}\"", c["box"]))
    reported = {c["text"] for c in pc["controls"] if not has(names, c["text"])}  # already listed as a control
    for t in pc["texts"]:
        if len(t["text"]) > 1 and t["text"] not in reported and not has(everything, t["text"]):
            what = "content lost on phone: "
            if re.search(r"\d", t["text"]):
                # a bare number means nothing without the text before it
                what = "value lost on phone: " + ("" if re.search(r"[^\W\d_]{4}", t["text"]) else f"\"{t['label'][:40]}\" = ")
            out.append((f"{what}\"{t['text'][:60]}\"", t["box"]))
    return out


def compare(pc, phone):
    """(message, pc box or None, phone box or None) for each parity finding."""
    out = [(message, box, None) for message, box in lost(pc, phone)]
    grids = {g["key"]: g for g in phone["grids"]}
    for g in pc["grids"]:
        other = grids.get(g["key"])
        if other and g["cols"] in (3, 4) and other["cols"] == 1 and other["items"] >= 3:
            out.append((f"grid {g['key']}: {g['cols']} columns on PC, 1 on phone (expected 2x2)", g["box"], other["box"]))
    pc_boxes = {t["text"]: t["box"] for t in pc["texts"]}
    for t in phone["ellipsis"]:
        out.append((f"ellipsis mid-word: \"{t['text'][:60]}\"", pc_boxes.get(t["text"]), t["box"]))
    for t in phone["orphans"]:
        out.append((f"orphan last line \"{t['word']}\": \"{t['text'][:60]}\"", pc_boxes.get(t["text"]), t["box"]))
    return out


def crop(page, box):
    """PNG of a box (page coordinates) with a margin; the whole page when there is no box."""
    width, height = page.evaluate("[document.documentElement.scrollWidth, document.documentElement.scrollHeight]")
    if box is None:
        return page.screenshot(full_page=True)
    x, y = max(box[0] - 16, 0), max(box[1] - 16, 0)
    w, h = min(box[2] + 32, width - x), min(box[3] + 32, height - y, 900)
    if w < 1 or h < 1:
        return page.screenshot(full_page=True)
    return page.screenshot(full_page=True, clip={"x": x, "y": y, "width": w, "height": h})


def side_by_side(browser, left, right, path):
    ctx = browser.new_context(viewport={"width": 1200, "height": 200})
    page = ctx.new_page()
    images = "".join(
        f"<figure style='margin:0;font:14px sans-serif'><figcaption>{title}</figcaption>"
        f"<img style='max-width:{width}px;border:1px solid #f00' src='data:image/png;base64,{base64.b64encode(png).decode()}'></figure>"
        for title, width, png in (("PC", 800, left), ("Phone", 390, right)))
    page.set_content(f"<body style='display:flex;gap:12px;align-items:flex-start;margin:8px'>{images}</body>")
    page.screenshot(path=str(path), full_page=True)
    ctx.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--themes", default="light,dark")
    ap.add_argument("--locales", default="en-US")
    ap.add_argument("--init", default="", help="JS run before page scripts; {theme} and {locale} are replaced")
    ap.add_argument("--out", default="qa-shots")
    ap.add_argument("--viewports", default=VIEWPORTS, help="comma-separated WxH list")
    ap.add_argument("--short-phone", action="store_true", help=f"add {SHORT_PHONE}")
    ap.add_argument("--states", help="JSON file of named states, run after the page as loaded")
    ap.add_argument("--parity", action="store_true", help=f"compare {' and '.join(PHONES)} with {PC} (first theme)")
    ap.add_argument("--parity-ignore", action="append", default=[], metavar="REGEX", help="drop matching parity findings (intentional differences)")
    args = ap.parse_args()
    viewports = args.viewports.split(",") + ([SHORT_PHONE] if args.short_phone else [])
    themes, locales = args.themes.split(","), args.locales.split(",")
    states = load_states(args.states)
    out = pathlib.Path(args.out)
    rows = []

    def report(cells, failures, note="", shot=None):
        label = " | ".join(cells)
        rows.append((*cells, "FAIL" if failures else "PASS", str(len(failures))))
        if not failures:
            print(f"PASS {label}{note}")
            return
        out.mkdir(parents=True, exist_ok=True)
        path = out / (slug(label) + ".png")
        if shot:
            path.write_bytes(shot)
        print(f"FAIL {label}{note} -> {path if shot else out}")
        for line in failures:
            print(f"     {line}")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for url in args.urls:
            for state in states:
                for vp in viewports:
                    for theme in themes:
                        for locale in locales:
                            ctx, page, errors = open_state(browser, args, url, vp, theme, locale, state)
                            unchecked, shot, found = 0, None, []
                            try:
                                result = page.evaluate(CHECKS)
                                unchecked = result["unchecked"]
                                shot = page.screenshot(full_page=True)
                                found = result["failures"] + occlusion(page)
                            except Exception as e:
                                found.append(f"checks: {str(e)[:200]}")
                            failures = list(dict.fromkeys(errors + found))
                            report((url, state["name"], vp, theme, locale), failures, f" (unchecked text: {unchecked})", shot)
                            ctx.close()
                if not args.parity:
                    continue
                for locale in locales:
                    pc_ctx, pc_page, pc_errors = open_state(browser, args, url, PC, themes[0], locale, state)
                    occlusion(pc_page)  # scroll through once so lazy content is there
                    pc_page.evaluate(SCROLL_TOP)
                    pc = pc_page.evaluate(INVENTORY)
                    for vp in PHONES:
                        ctx, page, errors = open_state(browser, args, url, vp, themes[0], locale, state)
                        hidden = occlusion(page)
                        page.evaluate(SCROLL_TOP)
                        findings = compare(pc, page.evaluate(INVENTORY)) + [(line, None, None) for line in hidden]
                        findings = [f for f in findings if not any(re.search(rx, f[0]) for rx in args.parity_ignore)]
                        findings = list({f[0]: f for f in findings}.values())
                        cells = (url, state["name"], f"parity {vp}", themes[0], locale)
                        # a state that only one side reached makes the comparison meaningless
                        broken = [f"{where}: {e}" for where, errs in (("PC", pc_errors), ("phone", errors)) for e in errs if e.startswith("state not reached")]
                        report(cells, broken + [f[0] for f in findings])
                        cropped = [f for f in findings if f[1] or f[2]][:MAX_CROPS]
                        for i, (message, pc_box, phone_box) in enumerate(cropped, 1):
                            path = out / f"{slug(' '.join(cells))}_{i}.png"
                            try:
                                side_by_side(browser, crop(pc_page, pc_box), crop(page, phone_box), path)
                                print(f"     crop {i}: {message[:50]} -> {path}")
                            except Exception as e:
                                print(f"     crop {i} not saved: {str(e).splitlines()[0][:150]}")
                        ctx.close()
                    pc_ctx.close()
        browser.close()

    header = ("Page", "State", "Viewport", "Theme", "Lang", "Result", "Failures")
    widths = [max(len(r[i]) for r in [header, *rows]) for i in range(len(header))]
    print()
    for row in [header, tuple("-" * w for w in widths), *rows]:
        print("| " + " | ".join(c.ljust(w) for c, w in zip(row, widths)) + " |")
    failed = sum(r[5] == "FAIL" for r in rows)
    print(f"{failed} failing state(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
