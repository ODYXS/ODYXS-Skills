#!/usr/bin/env python3
"""Static part of the odyxs-launch SEO gate, on a built site folder (the web root) or one .html file.
Prints `file: rule: detail`. Exit 1 on a MUST failure, 0 otherwise.

Not checked here (check the served page): what JS renders, CSS visibility, HTTP status, content type,
whether og:image or a form action really answers.

Usage: python seo_launch_check.py PATH [--spa-fallback] [--allow-noindex GLOB]
"""
import argparse
import html.parser
import pathlib
import re
import sys
import urllib.parse

SKIP_DIRS = {'node_modules', '.git', 'vendor'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
OG = ('og:url', 'og:title', 'og:description', 'og:image')


class Page(html.parser.HTMLParser):
    # shortcut: visibility is read from attributes and inline style only, a class that hides is not seen
    def __init__(self, text):
        super().__init__()
        self.stack = []  # (tag, hidden) of the open elements
        self.title, self.meta, self.canonical, self.hreflang = '', {}, None, {}
        self.headings, self.images, self.fields, self.labelled, self.actions = [], [], [], set(), []
        self.text, self.scripts = False, False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        hidden = (bool(self.stack) and self.stack[-1][1]) or 'hidden' in a or a.get('aria-hidden') == 'true' \
            or tag == 'template' or (tag == 'dialog' and 'open' not in a) \
            or bool(re.search(r'display\s*:\s*none|visibility\s*:\s*hidden', a.get('style', '')))
        if tag == 'meta':
            key = (a.get('name') or a.get('property', '')).lower()
            if key:
                self.meta[key] = a.get('content', '').strip()
        elif tag == 'link':
            rel = a.get('rel', '').lower().split()
            if 'canonical' in rel:
                self.canonical = a.get('href', '')
            if 'alternate' in rel and 'hreflang' in a:
                self.hreflang[a['hreflang'].lower()] = a.get('href', '')
        elif tag == 'script':
            self.scripts = True
        elif re.fullmatch(r'h[1-6]', tag) and not hidden:
            self.headings.append(int(tag[1]))
        elif tag == 'img' and 'alt' not in a:
            self.images.append(a.get('src', '')[:80])
        elif tag == 'label' and a.get('for'):
            self.labelled.add(a['for'])
        elif tag == 'form' and 'action' in a:
            self.actions.append(a['action'].strip())
        if tag in ('input', 'select', 'textarea') and a.get('type', '').lower() not in ('hidden', 'submit', 'button', 'reset', 'image'):
            named = a.get('aria-label') or a.get('aria-labelledby') or any(t == 'label' for t, _ in self.stack)
            if not named:
                self.fields.append((a.get('id'), f'<{tag} name="{a.get("name", "")}" id="{a.get("id", "")}">'))
        if tag not in VOID:
            self.stack.append((tag, hidden))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        tags = [t for t, _ in self.stack]
        if 'title' in tags and 'svg' not in tags:
            self.title += data
        elif data.strip() and 'body' in tags and not {'script', 'style', 'noscript'} & set(tags):
            self.text = True


def route(path):
    """One spelling for a URL path or a file path: /a, /a.html, /a/ and /a/index.html are the same page."""
    path = '/' + urllib.parse.unquote(path).strip('/')
    path = re.sub(r'\.html?$', '', path)
    return re.sub(r'(^|/)index$', '', path).rstrip('/') or '/'


def absolute(url):
    return urllib.parse.urlparse(url).scheme in ('http', 'https')


def page_failures(page, noindex_ok):
    """(rule, detail) for one page on its own."""
    if page.scripts and not page.text and not page.headings:
        print('note: empty shell rendered by JS, h1 and headings not checked: check in the page', file=sys.stderr)
    else:
        count = page.headings.count(1)
        if count != 1:
            yield 'h1', f'{count} visible <h1> (need exactly 1)'
        for before, after in zip(page.headings, page.headings[1:]):
            if after > before + 1:
                yield 'headings', f'h{before} followed by h{after}'
    if not page.title.strip():
        yield 'title', 'missing'
    if not page.meta.get('description'):
        yield 'description', 'missing meta description'
    if not page.canonical or not absolute(page.canonical):
        yield 'canonical', f'missing or not absolute: {page.canonical!r}'
    for key in OG:
        value = page.meta.get(key)
        if not value:
            yield key, 'missing'
        elif key in ('og:url', 'og:image') and not absolute(value):
            yield key, f'not absolute: {value}'
    if 'noindex' in page.meta.get('robots', '').lower() and not noindex_ok:
        yield 'noindex', 'page is noindex (--allow-noindex if intended)'


def field_failures(page):
    for src in page.images:
        yield 'alt', f'<img> without alt: {src}'
    for ident, tag in page.fields:
        if not ident or ident not in page.labelled:
            yield 'label', f'no label or aria-label: {tag}'
    for action in page.actions:
        if action in ('', '#') or action.lower().startswith('javascript:') or 'example.com' in action:
            yield 'form-action', f'not a real endpoint: {action!r}'


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('path', type=pathlib.Path)
    ap.add_argument('--spa-fallback', action='store_true', help='unknown routes answer 200 by design: no 404.html needed')
    ap.add_argument('--allow-noindex', action='append', default=[], metavar='GLOB', help='file that is noindex on purpose')
    args = ap.parse_args()
    root = args.path
    if not root.exists():
        ap.error(f'no such path: {root}')
    files = [root] if root.is_file() else sorted(
        p for p in root.rglob('*.html') if not SKIP_DIRS & set(p.relative_to(root).parts))
    if not files:
        ap.error(f'no .html file in {root}')

    failures, pages, seen = [], {}, {}
    for file in files:
        page = Page(file.read_text(encoding='utf-8', errors='replace'))
        name = file.as_posix()
        failures += [(name, *f) for f in field_failures(page)]
        if file.name == '404.html':
            continue
        allowed = any(file.match(g) for g in args.allow_noindex)
        failures += [(name, *f) for f in page_failures(page, allowed)]
        pages[route(file.relative_to(root).as_posix() if root.is_dir() else file.name)] = (name, page)
        if 'noindex' in page.meta.get('robots', '').lower():
            continue
        for key, value in (('title', page.title.strip()), ('description', page.meta.get('description'))):
            if value:
                other = seen.setdefault((key, value), name)
                if other != name:
                    failures.append((name, key, f'same as {other}'))

    for path, (name, page) in pages.items():
        if page.hreflang and 'x-default' not in page.hreflang:
            failures.append((name, 'hreflang', 'no x-default'))
        for lang, url in page.hreflang.items():
            target = pages.get(route(urllib.parse.urlparse(url).path))
            if target and lang != 'x-default' and page.canonical not in target[1].hreflang.values():
                failures.append((name, 'hreflang', f'{target[0]} does not link back'))

    if root.is_dir():
        hosts = {urllib.parse.urlparse(p.canonical or '').netloc for _, p in pages.values()} - {''}
        for name, page in pages.values():
            image = urllib.parse.urlparse(page.meta.get('og:image', ''))
            if image.netloc in hosts and not (root / urllib.parse.unquote(image.path).lstrip('/')).is_file():
                failures.append((name, 'og:image', f'file not in the build: {image.path}'))
        where = root.as_posix()
        if not (root / 'robots.txt').is_file():
            failures.append((where, 'robots', 'no robots.txt'))
        if not args.spa_fallback and not (root / '404.html').is_file():
            failures.append((where, '404', 'no 404.html (--spa-fallback if unknown routes answer 200 by design)'))
        sitemap = root / 'sitemap.xml'
        if not sitemap.is_file():
            failures.append((where, 'sitemap', 'no sitemap.xml'))
        else:
            locs = re.findall(r'<loc>\s*(.*?)\s*</loc>', sitemap.read_text(encoding='utf-8', errors='replace'))
            listed = {route(urllib.parse.urlparse(u).path) for u in locs}
            public = {r for r, (_, p) in pages.items() if 'noindex' not in p.meta.get('robots', '').lower()}
            failures += [(sitemap.as_posix(), 'sitemap', f'public route not listed: {r}') for r in sorted(public - listed)]
            failures += [(sitemap.as_posix(), 'sitemap', f'listed route with no page: {r}') for r in sorted(listed - public)]

    for name, rule, detail in failures:
        print(f'{name}: MUST {rule}: {detail}')
    print(f'{len(files)} pages, {len(failures)} MUST failures', file=sys.stderr)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
