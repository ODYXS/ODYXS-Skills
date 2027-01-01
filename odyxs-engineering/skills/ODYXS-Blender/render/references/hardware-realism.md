# Hardware realism

Values that worked on one scene. Starting points, tune by test render.

## Materials (metallic 1 unless noted; base colour / roughness)
| Finish | Value |
|---|---|
| 6061 turned | 0.76 / 0.33 |
| 6061 bead-blasted | 0.46 / 0.44 |
| 304L stainless | 0.60 / 0.26 |
| 17-4PH | 0.40 / 0.30 |
| Ti-6Al-4V | 0.44 / 0.16 |
| A286 fasteners | 0.52 / 0.31 |
| Hard anodise (metallic 0) | 0.05 / 0.45 |
| Chrome rod (piston only) | 0.72 / 0.07 |

- Satin, not mirror chrome. Mirror finish only on pins, rod-end balls and piston rods.
- Neighbouring parts should not share one finish.
- Vary roughness and hue slightly per object (Object Info Random). Large noise reads as blotchy plaster.
- Turned parts: own local axis, radial tangent, anisotropy about 0.5, very fine lathe marks.
- Hot section: satin Inconel with narrow heat tint; copper-alloy liner where visible.
- Clean hardware: no rust, dust or chipped paint.

## Joints and hardware
- Aluminium welds: wide stacked dimes with a faint cleaning band, no tint. Stainless welds: narrow flat rippled bead, soft heat tint. Beads are not coils.
- Bellows: separate revolved convolutions with end collars, never a helix.
- Fasteners: 12-point cupped head with flange and washer; nuts with visible thread crests and chamfered tip; lockwire 0.81 mm double twist, 8 turns per inch, pigtail; torque stripes, desaturated.
- Markings: text converted to mesh, wrapped on the surface, no backing plate, nothing behind it. Fictional part numbers, no real company logos.

## Lighting and camera
- Black environment with narrow vertical softbox strips and a top softbox; separate dim gradient for the camera.
- Key area light (spread about 75 degrees), weak fill, two narrow strip rims.
- AgX, Medium High Contrast. Set exposure per scene and confirm with False Color.
- About 100 mm lens, f/5.6 for the hero, slightly low angle. Real scale, or depth of field reads as a miniature.
