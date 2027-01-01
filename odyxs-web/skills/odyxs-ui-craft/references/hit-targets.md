# Hit targets

Patterns and standards behind `SKILL.md` section 6. The target is the activation area, not the glyph. Padding counts: a 16px icon inside a 44px button passes.

## The four standards, kept apart

| Source | Level | Applies to | Spacing exception |
|---|---|---|---|
The headline sizes are in `SKILL.md` section 6. This table adds what each standard says beyond them.

| Source | Level | Notes | Spacing exception |
|---|---|---|---|
| WCAG 2.2 SC 2.5.8 Target Size (Minimum) | AA | CSS px, web. | Yes. A circle of the AA size, centred on each target's bounding box, must not intersect another target or another undersized circle. |
| WCAG 2.2 SC 2.5.5 Target Size (Enhanced) | AAA | CSS px, web. | No. |
| Apple HIG (Buttons, Accessibility) | Platform | Points. The default hit region is the 44 pt size. visionOS uses 60x60 pt. The minimum control on iOS and iPadOS is 28x28 pt. | The visual can be the 28 pt minimum if the hit region is the default. About 12 pt of padding around bezelled controls, about 24 pt around unbezelled ones. |
| Material 3 / Android | Platform | Touch is about 9mm. The pointer size is often 44x44 dp. At least 8dp between targets. | The hit area extends past the drawn control. |

Vercel guidance: the visual may be smaller than the AA minimum if the hit area meets it.

Agent default: the AA floor everywhere. The Apple/AAA size for primary and mobile controls. The Material size when the product is Material or Android-first.

## 2.5.8 tests

- **Square test:** an axis-aligned square of the AA size must fit entirely inside the target. A heavy `border-radius: 999px` on a box that small can fail, because the corners eat the square.
- **Spacing test:** undersized targets pass when their AA-size circles do not collide.

Sources for both: the Understanding documents and technique C42 listed in `sources.md`.

## Pseudo-element hitbox expansion

```css
/* 16px glyph, 44px target: the visual stays small */
.icon-btn {
  position: relative;
  width: 16px;
  height: 16px;
  padding: 0;
  border: 0;
  background: transparent;
}
.icon-btn::after {
  content: "";
  position: absolute;
  inset: -14px; /* 16 + 2 * 14 = 44 */
}

/* Floors through min-* (technique C42) */
.hit-24 { min-width: 24px; min-height: 24px; }
.hit-44 { min-width: 44px; min-height: 44px; }
.hit-48 { min-width: 48px; min-height: 48px; }

/* Label and control share one target: no dead zones (Vercel) */
.check {
  display: flex;
  align-items: center;
  gap: 8px;
  min-height: 44px;
  padding: 8px;
  margin: -8px;
}
```

`::after` with a negative `inset` expands the pointer box of the element that creates it. Keep `position: relative` on the control. Keep at least 8px of gap between targets so the expanded boxes do not overlap. If expansions must overlap, use padding on a wrapper instead.

## Exceptions, do not "fix"

- Inline links inside sentences (2.5.8 and 2.5.5 inline exception).
- Unmodified user-agent controls.
- Essential map pins.

## Defects to look for

- A 12px close icon with no padding, 4px from another close icon.
- A hit area smaller than the visible hover background.
- Expanded hit boxes that overlap, so the wrong control wins.
- Claiming the AAA size when the policy is AA. Still aim for the larger size on primary controls.
