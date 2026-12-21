# CSS patterns

Full versions and checks for `SKILL.md` section 5.

## Subgrid for card alignment

Nested grids do not share tracks. Subgrid reuses the parent's tracks, so titles, bodies and actions line up across a row. Baseline: widely available since September 2023.

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  grid-template-rows: auto auto 1fr auto; /* title, meta, body, action */
  gap: 24px 16px;
}
.card {
  display: grid;
  grid-row: span 4;              /* spans the tracks it inherits */
  grid-template-rows: subgrid;
  row-gap: 8px;
  padding: 16px;
  border-radius: 12px;
  box-shadow: var(--shadow-border);
}
.card h3 { grid-row: 1; margin: 0; }
.card .meta { grid-row: 2; }
.card .body { grid-row: 3; }
.card .action { grid-row: 4; align-self: end; }
```

Checks:
1. `span N` equals the number of inner slots.
2. Padding and border on the subgrid element eat its edge tracks. If alignment slips, move the padding to an inner wrapper.
3. `gap` is inherited. Set `row-gap` explicitly for tighter internals.

## Tabular numerals

Baseline, widely available since January 2020. Maps to OpenType `tnum`. Pair with `lining-nums` for UI. Use `oldstyle-nums` only in editorial prose.

```css
table, .price, .timer, .stat, [data-numeric] {
  font-variant-numeric: tabular-nums lining-nums;
  font-feature-settings: "tnum" 1, "lnum" 1; /* extra lock if a webfont ignores the property */
}
td.num, .stat { text-align: end; }
```

If the font file lacks `tnum`, set that one cell in a mono face (Geist Mono, Berkeley Mono, `ui-monospace`).

## Baseline alignment

```css
.lockup { display: flex; align-items: baseline; gap: 8px; }
.lockup .icon {
  width: 1em;
  height: 1em;
  align-self: center;            /* icons have no baseline */
  transform: translateY(-0.05em); /* optical centre toward cap height */
}
.row-nums { display: flex; align-items: baseline; gap: 12px; }
```

In grid use `align-items: first baseline` when one row mixes type sizes. Do not baseline-align a 32px icon to 14px type.

## text-wrap

| Value | Use | Limit |
|---|---|---|
| `balance` | Headings, captions, pull quotes | Chromium: 6 lines or fewer. Firefox: 10 or fewer. Safari: no published cap. Makes the block narrower than its container. |
| `pretty` | Body copy, to avoid orphan last words | Chromium historically checks the last ~4 lines, and the last line under a third of the width. Slower. |
| `wrap` | Performance-critical, huge lists | The default. |
| `stable` | `contenteditable` | Does not reflow lines above the caret. |

Vercel applies `balance` broadly to avoid widows and orphans; prefer `pretty` on long body copy.

## Measure

Bringhurst: 45-75 characters is satisfactory for a single serif column, 66 is widely ideal, multi-column text wants 40-50. Butterick allows 45-90. `ch` is the width of `0`, so Latin lowercase often yields slightly more than 66 letters: measure real glyphs and trim if needed.

```css
.prose { max-width: 66ch; margin-inline: auto; } /* centre only if the column is meant to be centred */
.prose-wide { max-width: 75ch; }
.prose-narrow { max-width: 45ch; }               /* captions, sidebars */
```

Tables, nav and dashboards are not reading columns: do not wrap a settings page. Do wrap docs, blog, legal text and empty-state paragraphs.
