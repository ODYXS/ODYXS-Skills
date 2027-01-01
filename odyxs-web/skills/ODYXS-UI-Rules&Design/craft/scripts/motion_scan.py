#!/usr/bin/env python3
"""Scan .css, .tsx and .html files for motion that breaks ODYXS-UI-Rules&Design section 8: `transition: all`,
transitions or keyframes on non-compositor properties, and motion with no reduced-motion coverage.
Prints `File:line | Property | Fix`. Exit 1 on hits; SHOULD rows (colour) alone exit 0.

Usage: python motion_scan.py PATH [PATH ...]
"""
import pathlib
import re
import sys

SUFFIXES = {'.css', '.tsx', '.html'}
SKIP_DIRS = {'node_modules', 'dist', 'build', '.git', 'vendor'}
GPU = {'transform', 'translate', 'rotate', 'scale', 'opacity', 'visibility', 'display', 'overlay', 'none'}
COLOUR = re.compile(r'(color|fill|stroke|(border|outline)(-\w+)*-color|(background|caret|text-decoration)-color)$')
FIXES = (
    (r'all$', 'name the properties: transform and/or opacity'),
    (r'box-shadow$', 'put the end shadow on a ::after and transition its opacity'),
    (r'(-webkit-)?(backdrop-)?filter$', 'keep the filter static; cross-fade the opacity of a pre-filtered layer'),
    (r'((min|max)-)?(width|height)$|flex|grid', 'use transform: scale(), or swap at once and fade with opacity'),
    (r'(top|right|bottom|left|inset.*)$', 'use transform: translate()'),
    (r'(margin|padding|gap)', 'keep the space static; move with transform: translate()'),
    (r'background', 'put the end background on a layer; animate its opacity or transform'),
    (r'--', 'a custom property repaints every frame; animate transform or opacity of a layer'),
)
TIME = re.compile(r'-?(\d*\.)?\d+m?s$')
TIMING = re.compile(r'(ease(-in|-out|-in-out)?|linear|step-start|step-end|normal|allow-discrete)$|[\w-]+\(')


def split(text, sep):
    """Split on `sep` (a regex for one char) outside brackets and quotes."""
    parts, depth, quote, cur = [], 0, '', ''
    for ch in text:
        if quote:
            quote = '' if ch == quote else quote
        elif ch in '"\'':
            quote = ch
        elif ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        elif depth == 0 and re.match(sep, ch):
            parts.append(cur)
            cur = ''
            continue
        cur += ch
    return [p.strip() for p in parts + [cur] if p.strip()]


def declarations(css, first_line=1):
    """Yield (line, [preludes], property, value) for every declaration."""
    css = re.sub(r'/\*.*?\*/', lambda m: '\n' * m[0].count('\n'), css, flags=re.S)
    stack, buf, line, start, depth, quote = [], '', first_line, first_line, 0, ''
    for ch in css + ';':
        if not buf.strip():
            start = line
        line += ch == '\n'
        if quote:
            quote = '' if ch == quote else quote
        elif ch in '"\'':
            quote = ch
        elif ch in '()':
            depth += 1 if ch == '(' else -1
        elif depth <= 0 and ch in '{};':
            if ch == '{':
                stack.append(' '.join(buf.split()))
            else:
                prop, colon, value = buf.partition(':')
                if colon:
                    yield start, list(stack), prop.strip().lower(), value.strip()
                if ch == '}' and stack:
                    stack.pop()
            buf = ''
            continue
        buf += ch


def sources(path):
    """Declarations found in one file, whatever its type."""
    text = path.read_text(encoding='utf-8', errors='replace')
    line_of = lambda i: text.count('\n', 0, i) + 1
    if path.suffix == '.css':
        yield from declarations(text)
        return
    if path.suffix == '.html':
        for m in re.finditer(r'<style[^>]*>(.*?)</style>', text, re.S | re.I):
            yield from declarations(m[1], line_of(m.start(1)))
        for m in re.finditer(r'\sstyle\s*=\s*(["\'])(.*?)\1', text, re.S | re.I):
            for _, _, prop, value in declarations(m[2]):
                yield line_of(m.start(2)), ['[inline style]'], prop, value
        return
    # tsx: style objects only. shortcut: el.animate() and utility classes are not read, check those by hand
    for m in re.finditer(r'\b(transition|transitionProperty|animation|animationName)\s*:\s*([\'"`])(.*?)\2', text, re.S):
        prop = re.sub(r'[A-Z]', lambda c: '-' + c[0].lower(), m[1])
        yield line_of(m.start()), ['[inline style]'], prop, m[3]


def transitioned(prop, value):
    """Property names a transition or transition-property declaration moves."""
    value = value.replace('!important', '').strip()
    if value in ('none', 'inherit', 'initial', 'unset', 'revert'):
        return
    for part in split(value, ','):
        if prop == 'transition-property':
            yield part
            continue
        words = split(part, r'\s')
        names = [w for w in words if not TIME.match(w) and not TIMING.match(w)]
        if names:
            yield names[0]
        elif len(words) > 1 or TIME.match(words[0]):
            yield 'all'


def stops(prop, value):
    """The motion kind a reduced-motion declaration switches off or makes instant, else None."""
    kind = prop.split('-')[0]
    value = value.replace('!important', '').strip()
    off = value == 'none' if prop == kind else prop.endswith('-duration') and re.match(r'(0?\.0*)?[01]m?s$|0m?s$', value)
    return kind if kind in ('transition', 'animation') and off else None


def selectors(stack):
    out = ['']
    for prelude in stack:
        if not prelude.startswith('@'):
            out = [(s.replace('&', o) if '&' in s else f'{o} {s}').strip() for o in out for s in split(prelude, ',')]
    return [re.sub(r':(hover|active|focus-visible|focus-within|focus)\b', '', s) for s in out]


def covered(selector, rules):
    pseudo = re.search(r'::[\w-]+(\([^)]*\))?$', selector)
    for rule, important in rules:
        if rule == selector:
            return True
        if not important:
            continue  # a weaker selector without !important loses to the rule it should stop
        if selector.endswith(' ' + rule):
            return True
        scope, star, tail = rule.rpartition('*')
        if star and tail == (pseudo[0] if pseudo else '') and selector.startswith(scope):
            return True
    return False


def main(args):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    files = []
    for arg in map(pathlib.Path, args):
        if not arg.exists():
            print(f'no such path: {arg}', file=sys.stderr)
            return 2
        found = [arg] if arg.is_file() else sorted(
            p for p in arg.rglob('*') if not SKIP_DIRS & set(p.relative_to(arg).parts))
        files += [p for p in found if p.suffix in SUFFIXES and p.is_file()]
    if not files:
        print(__doc__, file=sys.stderr)
        return 2

    hits, animated, reduced = [], [], {'transition': [], 'animation': []}
    for path in files:
        for line, stack, prop, value in sources(path):
            where = f'{path.as_posix()}:{line}'
            at = ' '.join(p for p in stack if p.startswith('@'))
            calm = re.search(r'prefers-reduced-motion\s*:\s*(reduce|no-preference)', at)
            calm = calm[1] if calm else None
            if calm == 'reduce' and stops(prop, value):
                reduced[stops(prop, value)] += [(s, '!important' in value) for s in selectors(stack)]
            if re.search(r'@(-webkit-)?keyframes', at):
                moved = [] if prop.endswith('animation-timing-function') else [prop]
            elif prop.removeprefix('-webkit-') in ('transition', 'transition-property'):
                moved = list(transitioned(prop.removeprefix('-webkit-'), value))
            else:
                moved = []
            for name in moved:
                name = name.removeprefix('-webkit-')
                if name in GPU:
                    continue
                if COLOUR.match(name):
                    fix = 'SHOULD: fine on a small element only; else cross-fade a layer with opacity'
                else:
                    fix = next((f for rx, f in FIXES if re.match(rx, name)), 'animate transform or opacity instead')
                hits.append((where, name, fix))
            kind = prop.split('-')[0]
            moves = prop in ('transition', 'transition-property', 'animation', 'animation-name')
            if moves and not calm and value.replace('!important', '').strip() not in ('none', 'inherit', 'initial', 'unset'):
                animated.append((where, kind, selectors(stack)))

    for where, kind, sels in animated:
        bare = [s for s in sels if not covered(s, reduced[kind])]
        if bare:
            hits.append((where, f'{kind} (no reduced-motion)', f'add under prefers-reduced-motion: reduce '
                         f'`{", ".join(bare)} {{ {kind}: none }}`'))

    hits = list(dict.fromkeys(hits))
    if hits:
        print('File:line | Property | Fix')
        for hit in hits:
            print(' | '.join(hit))
    failed = sum(not fix.startswith('SHOULD') for _, _, fix in hits)
    print(f'{len(files)} files, {failed} hits, {len(hits) - failed} SHOULD', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
