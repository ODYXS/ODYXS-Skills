---
name: odyxs-technical-render
description: >
  Photoreal aerospace-hardware look and technical renders in Blender: materials, welds, fasteners,
  lockwire, studio lighting, Cycles and AgX, turntable, exploded view, methalox ignition and plume,
  and proof shots that show what they claim. Use for "rendu réaliste", "realistic render", "ça fait
  chrome", "ça fait jouet", "pas de primitives", "render the ignition", "allumage", plume, shock
  diamonds. Not for promo videos of websites (odyxs-brag-video) or sound.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Technical render

## Look bar (hard rule)
Every render must look like an official product render of real flight hardware: precise, clean, restrained, photoreal. Never: plastic or chrome-everything materials, perfectly sharp edges, floating or primitive-looking parts, oversaturated colour, cartoon flames, fake lens flares, cluttered backgrounds.

## Look check before showing any render
Make a contact sheet (hero, side, joint close-up, underside), score it and fix every miss first:
- [ ] edges bevelled and catching light
- [ ] materials distinct (copper, Inconel, steel, aluminium) with roughness variation
- [ ] welds, bolts and clamps visible and believable close up
- [ ] no part reads as a sticker or floats
- [ ] lighting shapes the forms; rim light separates the silhouette
- [ ] False Color checked: only tiny specular points clip
- [ ] plume matches the propellant and the ambient pressure

Report the score with the render.

## References
- Materials, welds, fasteners, markings, lighting, camera: `references/hardware-realism.md`.
- Ignition, plume, animation, compositing: `references/ignition.md`.
- Terms: `../../references/engineering-glossary.md`. Traps: `../../references/lessons.md`.

## Rules
- Suspect geometry before textures when something looks like a sticker or floats.
- Open every verification shot and check it shows what it claims; a shot that hides the joint proves nothing. Join views into one image before reading.
- Test renders first (2 to 4 views plus False Color). Full or 4K renders only when asked, in the background. No re-render unless asked or needed for a gate.
- Judge realism on a Cycles render, never a viewport capture.

## Outputs
`render_stills.py`, `render_ignition.py`, stills, video, render settings and times.

## Defers to
`odyxs-media:odyxs-real-sound`, `odyxs-media:odyxs-real-sfx` and `odyxs-earshot` for sound, only if sound is asked for. `odyxs-model-checks` for any geometry defect found in a render.

## Does not redo
Modelling, checks, promo-video briefs.
