# Anti-slop

Unconstrained models converge on Tailwind and shadcn priors. Reject these unless the brand already is them. `GUIDE.md` section 7 points here.

The host design system wins over this list: ODYXS liquid glass is allowed in projects that use it.

## Reject list

1. Purple, indigo or violet to pink or cyan gradients on heroes, buttons or type (`from-indigo-500 to-purple-600`).
2. Centred hero: pill badge, huge heading, grey subhead, two CTAs ("Get started" / "Learn more").
3. Three identical feature cards: icon in a rounded square, equal padding, equal radius.
4. Inter, Roboto or the system-ui stack as an unexamined display face. Fine as the UI sans if the product already uses it.
5. Glassmorphism, aurora blobs and coloured glow shadows (`0 0 20px` accent).
6. Emoji as UI icons. Sparkle or wand "AI" chips.
7. Cards in cards in cards. A bordered container around every group.
8. One radius for buttons, inputs, cards and modals.
9. Grey on grey on grey: a new `--neutral-N` for each element, or low-contrast `#6b7280` body text on white.
10. Type sizes 13, 14, 15, 16 and 17px on one screen with no scale. Off-grid spacing (13, 15, 22).
11. `transition: all`. Bounce or elastic on every hover. Fade-up-on-scroll on every section.
12. Copy such as "unleash", "supercharge", "elevate", "seamless", "next-gen".

Also reject: boxing every card in a heavy border, mixed centre and left alignment in one band, uniform equal spacing everywhere, non-concentric nested radii, unaligned icons, missing `tabular-nums`, tiny hit boxes, decorative clutter. The numeric rules for these are in `GUIDE.md`.

Further defaults to refuse unless the brief earns them (adapted from pbakaus/impeccable, Apache-2.0, Paul Bakaus; reworded, see NOTICE.md):

- A coloured bar down one side of a rounded box.
- An eyebrow label above each heading, or 01 / 02 / 03 markers on content that is not a sequence.
- Gradient text. Hard offset shadows (`4px 4px 0`) outside a neobrutalist design.
- Grey secondary text on a coloured surface: tint it from that hue.
- A modal for a task that needs neither interruption nor protected focus.

## Second-order slop

After purple is banned, models fall to the next default: oatmeal canvas, oversized serif, terracotta or sage, monospace eyebrows. That is also a default. Pick one accent, one display face with a stated reason, and an asymmetric or content-driven layout.

## Positive replacements

- One neutral canvas, tinted, not pure `#000` or `#fff`.
- One accent.
- Hairline at 8% opacity.
- Layered shadows at 4-6% opacity.
- Geist or a product-specific grotesk when the look is Vercel-like. Inter Display only when Linear-like density is the brief.
- A left rail.
- A two-column or bento layout instead of three equal cards.

## Craft voices, and what to take from each

URLs are in `sources.md`.

| Voice | Take |
|---|---|
| Vercel Web Interface Guidelines | Optical ±1px. Nested radii. `tabular-nums`. Hit target above the AA floor, and 44px on mobile. `:focus-visible`. No `transition: all`. Crisp semi-transparent borders with layered shadows. |
| Apple HIG (Layout, Buttons, Accessibility) | Alignment plus indent for hierarchy. 44x44 pt hit region. 28x28 pt minimum visual. 12 and 24 pt spacing around bezels. |
| Material 3 | Padding in 4dp increments. Concentric `outer - pad = inner`. Touch and pointer target sizes. 8dp or more between targets. The shape scale. |
| Refactoring UI (Wathan, Schoger) | 25% minimum jump between scale values. Inner smaller than outer. Heading attached to the following copy. Padding never in `em`. |
| Emil Kowalski | Tooltip: delay the first, make its peers instant. Animate `transform` and `opacity` on the compositor. `clip-path` active states. Correct `transform-origin`. Layered shadows. |
| Rauno Freiberg | Stripe-like dotted grid lines with a mask. Hanging quotes via `text-indent: -0.4em`. `display: contents` for grid guides. Generous invisible hit padding. |
| Paco Coursey | Vercel design system and dashboard craft. Linear design engineering. Credited in the Vercel guidelines. |
| Linear | Hairline at 5-8% white. L-shaped chrome. Label, icon and button alignment in the sidebar. Density as a product choice. 2026 refresh: dimmer sidebar, compact tabs, fewer icons. |
| Swiss grid (Muller-Brockmann) | Modular columns. Margin larger than gutter. Flush-left, ragged-right. Thin rules. Baseline grid. |
| W3C | Target size criteria and technique C42. CSS Inline 3 (`text-box-*`). CSS Text 4 (`hanging-punctuation`, `text-wrap`). |
