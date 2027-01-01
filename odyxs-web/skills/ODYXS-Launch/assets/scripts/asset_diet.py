#!/usr/bin/env python3
"""Check a built folder against the ODYXS-Launch asset budgets. Prints `file: rule: detail`, then each HTML
size with its gzip size. Exit 1 on a MUST failure, 0 otherwise (SHOULD rows alone pass).

Not checked here: which image is below the fold, which image is the hero when nothing names it
(fetchpriority="high" or "hero" in id/class), unused font weights and scripts.

Usage: python asset_diet.py FOLDER
"""
import argparse
import gzip
import html.parser
import pathlib
import re
import sys
import urllib.parse

SKIP_DIRS = {'node_modules', '.git', 'vendor'}
FONTS = {'.woff', '.woff2', '.ttf', '.otf'}
RASTER = re.compile(r'\.(png|jpe?g|gif|bmp|tiff?)$|^data:image/(png|jpe?g|gif|bmp)', re.I)
BASE64 = re.compile(r'data:image/[\w.+-]+;base64,([A-Za-z0-9+/=]+)')
CSS_URL = re.compile(r'url\(\s*[\'"]?([^\'")]+)')
BASE64_MAX, HTML_SHOULD, HTML_WARN = 4 * 1024, 100 * 1024, 150 * 1024


def raster(url):
    return bool(RASTER.search(url if url.startswith('data:') else urllib.parse.urlparse(url).path))


class Page(html.parser.HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.found = []  # (line, level, rule, detail)
        self.modern = False  # inside a <picture> that already offers WebP or AVIF
        self.feed(text)

    def add(self, level, rule, detail):
        self.found.append((self.getpos()[0], level, rule, detail))

    def handle_endtag(self, tag):
        if tag == 'picture':
            self.modern = False

    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        src = a.get('src', '')
        short = src[:60]
        if tag == 'source' and re.search(r'image/(webp|avif)|\.(webp|avif)\b', a.get('type', '') + a.get('srcset', '')):
            self.modern = True
        elif tag == 'img':
            if raster(src) and not self.modern:
                self.add('MUST', 'format', f'raster image is not WebP or AVIF: {short}')
            if not re.search(r'\.svg($|\?)|^data:image/svg', src) and src and not (a.get('width') and a.get('height')):
                self.add('MUST', 'dimensions', f'<img> without width and height: {short}')
            hero = a.get('fetchpriority') == 'high' or 'hero' in f'{a.get("id", "")} {a.get("class", "")}'.lower()
            if hero and a.get('loading') == 'lazy':
                self.add('MUST', 'hero-lazy', f'hero image is lazy: {short}')
        elif tag in ('audio', 'video') and 'autoplay' not in a and a.get('preload') not in ('none', 'metadata'):
            self.add('SHOULD', 'preload', f'<{tag}> without preload="none"')
        elif tag == 'link' and a.get('rel') == 'preload' and a.get('as') in ('audio', 'video'):
            self.add('SHOULD', 'preload', f'{a.get("as")} is preloaded: {a.get("href", "")[:60]}')


def check(path, text):
    """(line, level, rule, detail) for one HTML or CSS file."""
    line = lambda i: text.count('\n', 0, i) + 1
    for m in BASE64.finditer(text):
        size = len(m[1].rstrip('=')) * 3 // 4
        if size > BASE64_MAX:
            yield line(m.start()), 'MUST', 'inline-base64', f'{size / 1024:.1f} KB decoded (budget 4 KB)'
    for m in CSS_URL.finditer(text):
        # a small inline icon is covered by the base64 budget
        if not m[1].startswith('data:') and raster(m[1]):
            yield line(m.start()), 'MUST', 'format', f'raster image is not WebP or AVIF: {m[1][:60]}'
    if path.suffix == '.html':
        yield from Page(text).found


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('folder', type=pathlib.Path)
    root = ap.parse_args().folder
    if not root.is_dir():
        ap.error(f'not a folder: {root}')
    files = sorted(p for p in root.rglob('*') if p.is_file() and not SKIP_DIRS & set(p.relative_to(root).parts))
    texts = {p: p.read_text(encoding='utf-8', errors='replace') for p in files if p.suffix in ('.html', '.css', '.js')}
    if not any(p.suffix in ('.html', '.css') for p in texts):
        ap.error(f'no .html or .css file in {root}')

    rows, sizes = [], []
    for path, text in texts.items():
        if path.suffix == '.js':
            continue
        rows += [(f'{path.as_posix()}:{n}', level, rule, detail) for n, level, rule, detail in check(path, text)]
        if path.suffix == '.html':
            data = path.read_bytes()
            sizes.append(f'{path.as_posix()}: size: {len(data)} bytes, {len(gzip.compress(data))} gzip')
            if len(data) > HTML_SHOULD:
                over = 'above the 150 KB warning' if len(data) > HTML_WARN else 'over the 100 KB budget'
                rows.append((path.as_posix(), 'SHOULD', 'html-size', f'{len(data) / 1024:.0f} KB, {over}'))
    for font in (p for p in files if p.suffix.lower() in FONTS):
        if not any(font.name in t or urllib.parse.quote(font.name) in t for t in texts.values()):
            rows.append((font.as_posix(), 'SHOULD', 'unused-font', 'no HTML, CSS or JS file names it'))

    for where, level, rule, detail in rows:
        print(f'{where}: {level} {rule}: {detail}')
    for row in sizes:
        print(row)
    failed = sum(level == 'MUST' for _, level, _, _ in rows)
    print(f'{failed} MUST failures, {len(rows) - failed} SHOULD', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
