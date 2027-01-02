#!/usr/bin/env python3
"""Scan .css and .html files for the odyxs-ui-rules-design MUST and NEVER rules that literal values can prove:
spacing off the 4px grid, non-concentric radii, hit targets under 24px, outline removed with no focus-visible
replacement, numeric tables without tabular-nums, zoom disabled. Prints `File:line: rule: detail`.
Exit 1 on hits. Only literal px values are judged: var(), calc(), rem, em and % are left to the reader.

Usage: python ui_craft_scan.py PATH [PATH ...]
"""
import argparse
import html.parser
import pathlib
import re
import sys

sys.dont_write_bytecode = True  # no __pycache__ inside the installed skill
from motion_scan import SKIP_DIRS, selectors, sources, split  # noqa: E402

SUFFIXES = {'.css', '.html'}
SPACING = re.compile(r'(margin|padding)(-(top|right|bottom|left|block|inline)(-(start|end))?)?$|(grid-)?((row|column)-)?gap$')
CONTROL = re.compile(r'^(button|select)(?![\w-])|\[role=["\']?button|(btn|button)(?![\w-])')
VISIBLE_RING = re.compile(r'(outline|box-shadow|border|background|text-decoration|stroke)(-|$)')
NUMBER = re.compile(r'^[\s$€£+\-(]*\d[\d\s.,:]*\)?\s*(%|€|\$|£|k|M|ms|s|KB|MB)?$')
TABLE_TAGS = {'table', 'thead', 'tbody', 'tfoot', 'tr', 'td', 'th', 'html', 'body', ':root', '*'}


def px(value):
    """A single literal length in px, else None."""
    m = re.fullmatch(r'(-?\d*\.?\d+)(px)?', value.replace('!important', '').strip())
    return float(m[1]) if m and (m[2] or float(m[1]) == 0) else None


def last_compound(selector):
    return re.split(r'\s*[>+~]\s*|\s+(?![^\[(]*[\])])', selector)[-1]


class Html(html.parser.HTMLParser):
    """Viewport meta, tables with their class and id names, linked stylesheets."""

    def __init__(self, text):
        super().__init__()
        self.stack, self.tables, self.links, self.viewport, self.cell = [], [], [], [], None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        names = {'.' + c for c in a.get('class', '').split()} | ({'#' + a['id']} if a.get('id') else set())
        tabular = 'tabular-nums' in a.get('class', '') + a.get('style', '') or 'tnum' in a.get('style', '')
        if tag == 'meta' and a.get('name', '').lower() == 'viewport':
            self.viewport.append((self.getpos()[0], a.get('content', '')))
        elif tag == 'link' and 'stylesheet' in a.get('rel', ''):
            self.links.append(a.get('href', ''))
        if tag in ('meta', 'link', 'br', 'img', 'input', 'hr', 'source', 'col'):
            return
        self.stack.append((tag, names, tabular))
        if tag == 'table':
            self.tables.append({'line': self.getpos()[0], 'numbers': 0,
                                'names': set().union(*(n for _, n, _ in self.stack)),
                                'tabular': any(t for _, _, t in self.stack)})
        elif self.tables and any(t == 'table' for t, _, _ in self.stack):
            self.tables[-1]['names'] |= names
            self.tables[-1]['tabular'] |= tabular
            if tag == 'td':
                self.cell = ''

    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data

    def handle_endtag(self, tag):
        if tag == 'td' and self.cell is not None:
            self.tables[-1]['numbers'] += bool(NUMBER.match(self.cell.strip()))
            self.cell = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return


def removes_outline(prop, value):
    value = value.replace('!important', '').strip()
    return prop in ('outline', 'outline-style', 'outline-width') and value in ('none', '0', '0px')


def scan(files):
    """(where, rule, detail) over all files: a replacement ring or a tabular rule may live in another file."""
    hits, rules = [], []  # rules: {'where', 'selector', 'at', 'decls': {prop: (line, value)}}
    for path in files:
        blocks = {}
        for line, stack, prop, value in sources(path):
            if stack == ['[inline style]']:
                key, sels = (line, 'inline'), ['[inline style]']
            elif not stack or any('keyframes' in p or p.startswith('@font-face') for p in stack):
                continue
            else:
                key, sels = tuple(stack), selectors(stack)
                # selectors() drops focus states, which this scan needs
                full = ['']
                for prelude in stack:
                    if not prelude.startswith('@'):
                        full = [(s.replace('&', o) if '&' in s else f'{o} {s}').strip() for o in full for s in split(prelude, ',')]
                sels = full
            if SPACING.match(prop):
                plain = re.sub(r'[\w-]+\((?:[^()]|\([^()]*\))*\)', '', value)
                for number in re.findall(r'(?<![\w.#-])-?(\d*\.?\d+)px\b', plain):
                    if float(number) > 2 and float(number) % 4:
                        hits.append((f'{path.as_posix()}:{line}', 'MUST spacing', f'{prop}: {value} ({number}px is off the 4/8 scale)'))
            blocks.setdefault(key, (sels, {}))[1][prop] = (line, value)
        for key, (sels, decls) in blocks.items():
            at = ' '.join(p for p in key if isinstance(p, str) and p.startswith('@'))
            rules += [{'file': path.as_posix(), 'selector': s, 'at': at, 'decls': decls} for s in sels if s]

    merged = {}  # the same selector in the same file and at-rule is one element
    for r in rules:
        merged.setdefault((r['file'], r['at'], r['selector']), {}).update(r['decls'])

    # outline removed
    base = lambda s: re.sub(r':(focus-visible|focus-within|focus)\b', '', s).strip() or '*'
    ringed, shared = set(), set()  # selectors with a replacement ring; rules one of whose selectors is a focus one
    for (_, _, sel), decls in merged.items():
        if re.search(r':focus(-visible|-within)?\b', sel) and any(
                VISIBLE_RING.match(p) and not removes_outline(p, v) and v.strip() not in ('none', '0')
                for p, (_, v) in decls.items()):
            ringed.add(base(sel))
            # the ring may sit on a child or an ancestor (.a:focus-visible > b, :has(.a:focus-visible))
            ringed |= {c for c in re.findall(r'([^\s>+~(),:]*):focus(?:-visible|-within)?\b', sel) if c[:1] in ('.', '#')}
            shared |= {v for v in decls.values()}
    for (file, _, sel), decls in merged.items():
        if sel == '[inline style]' or ':not(:focus-visible)' in sel:
            continue
        removed = [(p, n, v) for p, (n, v) in decls.items() if removes_outline(p, v)]
        # `a:hover, a:focus-visible { background; outline: none }` is replaced for every selector of the rule
        replaced = any(v in shared for v in decls.values() if v[1] and removes_outline('outline', v[1])) \
            and any(VISIBLE_RING.match(p) and not p.startswith('outline') and v.strip() not in ('none', '0')
                    for p, (_, v) in decls.items())
        # a bare :focus-visible ring beats only selectors without class, id or attribute
        covered = base(sel) in ringed or (not re.search(r'[.#\[]', sel) and '*' in ringed)
        if removed and not replaced and not covered:
            prop, line, value = removed[0]
            hits.append((f'{file}:{line}', 'NEVER outline', f'`{sel}` {prop}: {value} with no :focus-visible replacement'))

    # hit targets
    expanded = {re.sub(r'::?(after|before)$', '', s) for (_, _, s), d in merged.items()
                if re.search(r'::?(after|before)$', s) and any(p.startswith('inset') or p in ('top', 'left') for p in d)
                and any(v.strip().startswith('-') for _, v in d.values())}
    big = {}  # a selector that gets a 24px floor or padding anywhere in the file
    for (file, _, sel), decls in merged.items():
        if any(p.startswith('padding') and px(v) != 0 for p, (_, v) in decls.items()) \
                or any(p in ('min-width', 'min-height') and (px(v) or 0) >= 24 for p, (_, v) in decls.items()):
            big[(file, sel)] = True
    for (file, _, sel), decls in merged.items():
        target = last_compound(sel)
        if '::' in target or not CONTROL.search(target) or sel in expanded or (file, sel) in big:
            continue
        for prop in ('width', 'height'):
            if prop in decls and (size := px(decls[prop][1])) is not None and 0 < size < 24:
                hits.append((f'{file}:{decls[prop][0]}', 'MUST hit-target', f'`{sel}` {prop} {size:g}px, under 24px'))

    # concentric radii, on "parent child" selectors
    for (file, at, sel), decls in merged.items():
        m = re.fullmatch(r'(.*?)(\s*>\s*|\s+)([^\s>+~]+)', sel)
        if not m or 'border-radius' not in decls:
            continue
        parent = merged.get((file, at, m[1]), {})
        inner, outer = px(decls['border-radius'][1]), px(parent.get('border-radius', (0, ''))[1])
        if inner is None or outer is None or inner >= 99 or outer >= 99:
            continue
        pad = px(parent.get('padding', (0, ''))[1])
        where = f'{file}:{decls["border-radius"][0]}'
        if inner > outer:
            hits.append((where, 'MUST radius', f'`{sel}` {inner:g}px is larger than its parent\'s {outer:g}px'))
        elif '>' in m[2] and pad is not None and pad < outer and abs(outer - inner - pad) > 1:
            hits.append((where, 'MUST radius', f'`{sel}`: parent {outer:g}px should be {inner:g} + {pad:g} padding (concentric)'))

    # tables and viewport meta
    tabular = [s for (_, _, s), d in merged.items()
               if any('tabular-nums' in v or 'tnum' in v for p, (_, v) in d.items() if p.startswith('font'))]
    names = {f.name for f in files if f.suffix == '.css'}
    for path in (f for f in files if f.suffix == '.html'):
        page = Html(path.read_text(encoding='utf-8', errors='replace'))
        for line, content in page.viewport:
            if re.search(r'user-scalable\s*=\s*(no|0)\b|maximum-scale\s*=\s*1(\.0*)?\b', content):
                hits.append((f'{path.as_posix()}:{line}', 'NEVER zoom-disabled', f'viewport `{content}`'))
        # a stylesheet we were not given could hold the rule: stay silent then
        if any(link.split('?')[0].rsplit('/', 1)[-1] not in names for link in page.links):
            continue
        for table in page.tables:
            covered = table['tabular'] or any(
                last_compound(s).split(':')[0] in TABLE_TAGS
                or set(re.findall(r'[.#][\w-]+', s)) & table['names'] for s in tabular)
            if table['numbers'] >= 2 and not covered:
                hits.append((f'{path.as_posix()}:{table["line"]}', 'MUST tabular-nums',
                             f'table with {table["numbers"]} numeric cells and no font-variant-numeric: tabular-nums'))
    return list(dict.fromkeys(hits))


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('paths', nargs='+', type=pathlib.Path)
    files = []
    for arg in ap.parse_args().paths:
        if not arg.exists():
            ap.error(f'no such path: {arg}')
        found = [arg] if arg.is_file() else sorted(
            p for p in arg.rglob('*') if not SKIP_DIRS & set(p.relative_to(arg).parts))
        files += [p for p in found if p.suffix in SUFFIXES and p.is_file()]
    if not files:
        ap.error('no .css or .html file found')
    hits = scan(files)
    for hit in hits:
        print(': '.join(hit))
    print(f'{len(files)} files, {len(hits)} failures', file=sys.stderr)
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main())
