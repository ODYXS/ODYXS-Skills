# Alignment rails

Patterns and rationale for the rail rules in `SKILL.md` section 1. Rule thresholds are stated there, not repeated here.

## Counting axes

Look at the left edge of titles, body text and labels in one column. Count distinct x-origins. Icons, titles and meta that each start at a different x are a defect. Apple HIG: aligned items read as related; indent only to show hierarchy.

## Flush rail with outward hover

Text stays locked to `--rail`. The hover fill extends `--hang` past it.

```css
.row {
  --rail: 16px;
  --hang: 8px;
  position: relative;
  padding-inline: var(--rail);
}
.row-interactive {
  cursor: pointer;
  border-radius: 8px;
}
.row-interactive::before {
  content: "";
  position: absolute;
  inset-block: 0;
  inset-inline: calc(var(--hang) * -1);
  border-radius: inherit;
  background: transparent;
  pointer-events: none; /* the row is the hit target; expansion is in hit-targets.md */
}
.row-interactive:hover::before,
.row-interactive:focus-visible::before {
  background: rgba(0, 0, 0, 0.04);
}

/* Alternate: pad, then pull back with a negative margin. The box grows, the text does not move. */
.nav-link {
  padding: 6px 8px;
  margin: -6px -8px;
  border-radius: 6px;
}
.nav-link:hover { background: rgba(0, 0, 0, 0.04); }
```

A hover background inset from the text makes the label look as if it jumps. Always grow outward.

## Hanging bullets, icons and quotes

```css
/* Icon hangs left of the rail; the label sits on it. 16px icon + 8px gap = 24px. */
.lockup {
  display: flex;
  align-items: center; /* cap-height refinement: see optical.md */
  gap: 8px;
  margin-inline-start: -24px;
}
.lockup .icon { flex: 0 0 16px; }

/* List markers hang; text aligns with the headings */
.prose ul {
  padding-inline-start: 0;
  list-style-position: outside;
  margin-inline-start: 1.25em;
}

/* Quotes: native hanging-punctuation is Safari-only, so ship the fallback */
blockquote {
  text-indent: -0.4em;
}
@supports (hanging-punctuation: first) {
  blockquote {
    text-indent: 0;
    hanging-punctuation: first last;
  }
}
```

Trailing chevrons and arrows may hang past the right rail.

`hanging-punctuation` support as of Dec 2026: Safari 17.4 to 27.x full, Safari 10 to 17.3 partial. Chrome, Edge and Firefox: not supported (Firefox none through 160+). Safari is still incomplete on ASCII `"` and `'` and on `force-end`. Hanging glyphs can create a horizontal scrollbar when the rail is flush to the viewport: keep an inset of at least 0.5em, or set `overflow-x: clip` on the parent.

## Hairline grids across systems

| System | Pattern | Check |
|---|---|---|
| Linear | 1px white at 5-8% on dark. Luminance steps before extra borders. Redesign goal: keep sidebar, tabs and headers visually aligned. | No 2px seams. No drop-shadow cards in the product chrome. |
| Stripe | Faint dashed vertical guides on the marketing canvas, hairline `#e5edf5`, CSS Grid for stripes. Rauno's Next.js site borrowed the dotted `repeating-linear-gradient` plus mask. | Guides sit on column edges, not mid-gutter. |
| Vercel | Deliberate alignment to grid, baseline and edge. Shadow-as-border is common on vercel.com. | One stroke per edge, not border plus outline plus ring. |
| Apple HIG | Align to make scanning easy. Indent for hierarchy. | Related items share an edge. |
| Swiss (Muller-Brockmann) | Modular fields, often 12 columns because 12 divides by 2, 3, 4 and 6. Margin larger than gutter. Flush-left, ragged-right. Thin rules. 8pt baseline. | Overlay columns are the content columns (`subgrid`, or the same `repeat(12, 1fr)` and gap). |

```css
/* Stripe-style dotted column rule (Rauno / Stripe technique) */
.grid-line {
  --color: rgba(0, 0, 0, 0.12);
  background-image: repeating-linear-gradient(to bottom, var(--color) 0 1px, transparent 1px 5px);
  mask-image: linear-gradient(to bottom, transparent, #000 24px, #000 calc(100% - 24px), transparent);
  width: 1px;
  pointer-events: none;
}

/* One 12-column grid, and a band that cannot drift from it */
.wrap {
  --cols: 12;
  --gutter: 24px;
  --margin: 64px;
  display: grid;
  grid-template-columns: repeat(var(--cols), minmax(0, 1fr));
  column-gap: var(--gutter);
  padding-inline: var(--margin);
}
.band {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: subgrid;
  column-gap: var(--gutter);
}
```

## Defects to look for

- Every block centred, including form labels.
- Icon, title and meta each on a different x-origin.
- Hover background inset from the text.
- Card border, inner card border and divider: three parallel lines 8px apart.
- Grid overlay drawn on `100vw` while the content is a max-width column, so the guides miss the type.
- `text-align: justify` on UI copy. Product UI and Swiss work use rag-right.
