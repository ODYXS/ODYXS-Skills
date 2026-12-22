# Rhythm, radius and edges

Patterns and rationale for `SKILL.md` sections 3 and 4. The scale, hairline and shadow tokens are defined once in `SKILL.md`; this file uses them by name.

## Why a 4/8 scale

Use an 8px base: even numbers survive 1.5x and 2x device pixel ratios. Allow 4px for icon-to-label gaps, hairline offsets and compact density. Material 3 pads in 4dp increments, with 2, 4 and 6dp for internals. Apple classic Aqua used 8px between controls and 20px window margins. Stripe marketing uses a 4px base on an 8px grid.

A linear "every 4px" scale fails at large sizes: 120 versus 124 is invisible. That is why the scale in `SKILL.md` grows by ratio (Refactoring UI). Do not add steps between its values.

## Inner gap smaller than outer gap

Gestalt proximity: related items share a small gap, groups are separated by a larger one. If inner equals outer, grouping is ambiguous, which is a functional bug.

Ordering guide, outermost to innermost:

```
page margin >= section gap >= card gap >= card padding >= item gap >= icon-label
  32-64px       24-64px        16-32px       12-24px         8-16px      4-8px
```

## Heading and body spacing

A heading belongs to the block after it, not the one before.

| Relationship | Token | Typical |
|---|---|---|
| Heading to first body line | `--s-2` to `--s-3` | 8-12px |
| Between body paragraphs | `--s-4` | 16px |
| Body to next heading (new section) | `--s-6` to `--s-8` | 32-64px |
| Label to field | `--s-2` | 8px |
| Field to field, same group | `--s-4` | 16px |
| Field group to field group | `--s-6` | 32px |

```css
h2 { margin-block: var(--s-6) var(--s-2); } /* before : after = 4:1 */
```

Do not scale section gaps with `em` of the heading. A 40px display title still wants about 8-12px to its lede, not `1em`.

## Density tiers

Material Web density uses a 4px interval: scale `0` is default, `-1`, `-2`, `-3` are denser. Height is base plus 4px times the scale.

| Tier | Row or control height | Padding | Use |
|---|---|---|---|
| Compact | 28-32px | 4-8px | Spreadsheets, code, admin tables (pointer) |
| Default | 36-44px | 8-12px | Product UI, desktop |
| Comfortable | 44-56px | 12-16px | Touch, marketing, onboarding |

Linear's product UI is a chosen compact tier (28-32px rows, 13px type, 1px hairlines), not accidental tightness. Linear marketing is the opposite (64px headlines, large section gaps). Do not mix tiers in one view without a density token.

## Concentric radius

Formula: `r_outer = r_inner + padding`, the same on every nested pair. Material 3: outer radius minus padding equals inner radius, for example 48dp - 14dp = 34dp. Vercel: child radius at most the parent's, concentric.

```css
.card {
  --pad: var(--s-4);
  --inner-r: 8px;
  padding: var(--pad);
  border-radius: calc(var(--inner-r) + var(--pad)); /* 24px */
}
.card .thumb,
.card .nested {
  border-radius: var(--inner-r);
}
.chip { border-radius: 999px; } /* pill inside a rounded rectangle: inner = min(height / 2, parent radius - pad) */
```

Check in a browser: `parseFloat(getComputedStyle(outer).borderTopLeftRadius) - parseFloat(getComputedStyle(outer).paddingTop)` equals the inner radius, within 0.5px for subpixels.

## Hairline border vs shadow ring

| Technique | CSS | Use |
|---|---|---|
| Hairline border | `border: 1px solid var(--hairline)` | Tables, toolbars, underlines, dark UI (Linear) |
| Shadow ring | `box-shadow: var(--shadow-border)` | Cards and inputs. Does not affect the box model. Animates cleanly. |
| Layered (Vercel) | Semi-transparent border plus ambient and direct shadows | Elevated surfaces with crisp edges |
| Parent-gap grid | Parent `background: var(--hairline); gap: 1px;` with opaque children | Card matrices without double seams |

```css
.card {
  border: 0;
  box-shadow: var(--shadow-border), var(--shadow-ambient), var(--shadow-direct);
}
.focus-ring:focus-visible {
  outline: none;
  box-shadow: var(--shadow-border), 0 0 0 3px rgba(0, 0, 0, 0.16);
}
```

A true `0.5px` border paints on some WebKit and high-DPI screens, but Chrome often snaps it to 1px. Prefer 1px at 8% opacity over a muddy 0.5px. Use `--hairline-dark` on dark surfaces.

## Avoiding double borders

- Adjacent cells that each have `border: 1px` make a 2px internal rule. Use `border-collapse`, or only `border-inline-end` and `border-block-end` plus a full border on the container, or the gap-1px-plus-parent-fill technique above.
- An input `border` plus a wrapper `box-shadow` ring in the same slot.
- A card border plus an inner image with its own 1px border and 0 radius: it breaks concentricity and doubles the edge.
- An `outline` and a `box-shadow` focus ring stacked (`outline: 2px` plus a ring utility).

## Defects to look for

- `gap: 13px`, `padding: 17px`: off the scale.
- Card padding 24px with card-to-card gap 16px: inner larger than outer.
- `h2 { margin-bottom: 2rem }` with `p { margin-top: 1.5rem }`: 3.5rem of mystery space.
- One density for a mobile marketing page and a data table.
- Same radius on parent and child: the inner corner looks thick.
- `rounded-2xl` on every size of control, from buttons to full-page sheets.
