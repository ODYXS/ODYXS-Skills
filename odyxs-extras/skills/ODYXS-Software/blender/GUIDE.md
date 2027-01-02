> Guide of `ODYXS-Software`. This file is not a skill and does not trigger on its own.
>
> **Open when** the task rebuilds a model in Blender or renders it there.
>
> **Skip when** the task is web 3D, part logic with no Blender step, or a website promo video.
>
> **Also open** `build/GUIDE.md` for the rebuild; `render/GUIDE.md` for materials, lighting, and stills.


# Blender build and technical render

Open a nested guide only when its row matches. Open both only when the task rebuilds and then renders.

| Open this guide only when | Read |
|---|---|
| The task rebuilds or models in Blender: gates, build script, or rigs | `build/GUIDE.md` |
| The task is materials, lighting, camera, stills, ignition, or plume | `render/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Concept models for visualisation only: nothing here is a design to build or fire.
- After each build step run the `ODYXS-Mechanical` checks, show previews and **wait for OK**.
- Test renders first; full or 4K renders only when asked. Open every verification shot before claiming what it shows.
