# Optical alignment

Geometry centres bounding boxes. The eye centres ink mass. Vercel guidance: adjust by ±1px when perception beats geometry. Rules and thresholds are in `SKILL.md` section 2; this file holds the patterns, the size table and the support matrix.

## Play triangles, chevrons, arrows

A right-pointing triangle has most of its area on the left, so its geometric centre looks 1-2px left of its optical centre. Nudge toward the point.

```css
.icon-play { transform: translateX(1px); }        /* 16-24px glyph */
.icon-play-lg { transform: translateX(0.06em); }  /* scales with type */
.icon-chevron-right { transform: translateX(0.5px); }
.icon-caret-down { transform: translateY(0.5px); }
```

Blur test (Gustavo Fior): apply `filter: blur(8px)` to the icon. The blob is the visual mass. Shift the icon until the blob sits on the button's centre. The amount is per icon.

## Curve overshoot

Round and pointed glyphs (O, C, S, A, V) extend past the cap line and baseline, or they look smaller than H, E and T. The same holds in UI:

- Circular avatars and pills: allow overshoot against a square icon in the same row, or shrink the circle optically.
- A rounded rectangle next to sharp ones needs a slightly larger box or it looks undersized.
- Badge dots centre on cap height, not the line box.

## Icon centring on cap height

`align-items: center` centres the icon in the line box, which includes half-leading. Icons then sit low beside capital-heavy labels such as "PDF" or "API".

```css
.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  line-height: 1;
  text-box-trim: trim-both;
  text-box-edge: cap alphabetic; /* padding measures from ink, not the em box */
  padding: 12px 16px;
}
@supports not (text-box-trim: trim-both) {
  .btn { padding-block: 11px 13px; }              /* empirical: 1px extra underneath */
  .btn .icon { transform: translateY(-0.5px); }
}
```

Shorthand for headings, labels and buttons:

```css
h1, h2, .label, .btn {
  text-box: trim-both cap alphabetic;
}
```

Notes: `text-box-edge` does nothing when trim is `none`. In Chrome and Safari `CSS.supports("text-box-edge", "alphabetic")` can fail; test with the two-keyword form `"text alphabetic"`. Support for inline elements is weaker than for blocks, so use it on buttons, headings and chips.

### Support as of late 2026

MDN marks `text-box-trim` and `text-box-edge` as Baseline 2026, newly available since August 2026.

| Engine | Support |
|---|---|
| Chrome | 133+ (key values); 133-162 current trains in Dec 2026 |
| Edge | 133+ (133-159) |
| Safari | 18.2-27.4 (TP) |
| Firefox | 154-165 |

Re-check this table before freezing a support matrix.

## Button padding

Do not set padding in `em` of the font: small buttons come out over-padded and large ones too airy. Pick values from the spacing scale. Horizontal padding grows faster than type as the button grows.

| Size | Type | padding-block | padding-inline | min-height | Radius |
|---|---|---|---|---|---|
| sm | 13-14px | 6px | 10-12px | 32px | 6px |
| md | 14-16px | 8-12px | 12-16px | 36-40px | 8px |
| lg | 16-18px | 12-14px | 16-20px | 44-48px | 8-10px |

For touch and primary controls keep the minimum height from the hit-target rules even when the type is 14px: grow the padding, not the type.

## Defects to look for

- `place-items: center` on a play button with no `translateX`.
- Icon `align-items: center` next to 11px caps in a 20px line height: the icon looks dropped.
- Equal `padding-block` derived from `1em` on every button size.
- `text-box-trim` shipped without `@supports` to a 2024-era browser target.
