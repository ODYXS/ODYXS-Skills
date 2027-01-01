---
name: odyxs-mechanical
description: >-
  Mechanical concept models: parts that are logical and assemblable, and script checks that pipes meet ports with no clashes. Use for "engineering-grade modelling", "flight-grade parts", "pièces détaillées", "qualité ingénierie", flanges, welds, bill of materials, "tuyaux qui ne sont pas connectés", "clash detection", "pièces qui flottent", gimbal range. Not for materials or renders (odyxs-blender-build) or web UI.
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Mechanical design and checks

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| Design or fix parts: function, sizing, manufacturing, joints, assembly, spec cards | `parts/GUIDE.md` |
| Prove by script that the model holds together: ports, overlaps, clearance, loose parts, gimbal range | `checks/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Concept models for visualisation only: no process parameters, no manufacturing, test or firing instructions.
- A model is checked by script, not by eye. Done only at 0 open ends, 0 wrong connections, 0 overlaps.
