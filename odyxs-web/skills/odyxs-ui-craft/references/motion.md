# Motion

Full patterns and checks for `SKILL.md` section 8. App UI only; landing page scroll effects belong to `odyxs-immersive-landing`.

## Why transform and opacity

The compositor can move and fade a layer without layout or paint. Everything else repaints, or reflows, on every frame, which is where dropped frames come from.

| Animating | Replace with |
|---|---|
| `width`, `height` | `transform: scale()`, or set the size at once and fade the content |
| `top`, `left`, `margin` | `transform: translate()` |
| `box-shadow` | a pseudo-element carrying the end shadow, fade its `opacity` |
| `filter`, `backdrop-filter` | keep it static; cross-fade a second, already filtered layer |
| `background`, `background-position`, gradient angle | a layer behind, moved or rotated with `transform` |

## Shadow on hover

```css
.card { position: relative; transition: transform var(--dur-2) var(--ease); }
.card::after {
  content: ""; position: absolute; inset: 0; border-radius: inherit;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
  opacity: 0; pointer-events: none; transition: opacity var(--dur-2) var(--ease);
}
.card:hover { transform: translateY(-2px); }
.card:hover::after { opacity: 1; }
```

## Glass stays static

The blur is set once. Only the layer's `opacity` or `transform` moves.

```css
.glass { backdrop-filter: blur(12px) saturate(1.6); transition: transform var(--dur-3) var(--ease), opacity var(--dur-2) var(--ease); }
```

## Tab or view switch

```css
.panel[data-enter] { animation: tab-in var(--dur-1) var(--ease); }
@keyframes tab-in { from { opacity: 0; transform: translateY(4px); } }
```

Keep the container height steady: stack old and new panels in one grid cell, or hold a `min-height`, so nothing below jumps.

## Reduced motion

Either wrap the motion, or switch it off:

```css
@media (prefers-reduced-motion: no-preference) {
  .sheet { animation: sheet-up var(--dur-3) var(--ease); }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
```

A bare `*` does not reach `::before` or `::after`, and without `!important` it loses to any class rule. `visibility` is switched at the end of a fade, not animated on its own. Motion started from JavaScript (`element.animate`, `requestAnimationFrame`) checks `matchMedia('(prefers-reduced-motion: reduce)')` itself.

## Nothing moves at rest

A loop (`infinite`) runs only while something is happening: loading, or hover on the one element that turns. An idle page runs no animation.

## ODYXS tokens

Use the host tokens. Where the ODYXS kit (`design.css`) is the host:

| Token | Value | Use |
|---|---|---|
| `--dur-1` | `.2s` | a hover |
| `--dur-2` | `.4s` | a state change |
| `--dur-3` | `.7s` | a view moving |
| `--dur-4` | `1.1s` | a scene |
| `--ease` | `cubic-bezier(.22,1,.36,1)` | default |
| `--spring` | `cubic-bezier(.34,1.32,.64,1)` | overshoot |
| `--soft-spring` | `cubic-bezier(.3,1.2,.55,1)` | gentle overshoot |

## Scan

```
python scripts/motion_scan.py src
```

Output is `File:line | Property | Fix`; exit 1 on hits. `SHOULD` rows are colour changes: keep them on small elements only.

It reads CSS, `<style>` blocks and inline style strings. It does not resolve the cascade (a later rule may already override a hit), read `element.animate` or utility classes, or know whether an element is small. Check those by hand, then run `odyxs-viewport-qa` to confirm the fixes changed nothing visible.

## Optional runtime check

Static scanning cannot see jank. If a switch or drawer still stutters, record `layout-shift` entries with a `PerformanceObserver` in Playwright while switching tabs and opening drawers. No script is shipped for this.
