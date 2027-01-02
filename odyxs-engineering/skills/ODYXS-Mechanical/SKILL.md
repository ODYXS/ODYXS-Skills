---
name: ODYXS-Mechanical
description: >-
  Mechanical concept models. Open parts when designing or fixing parts, joints, assembly, or a bill of materials. Open checks when proving by script that pipes meet ports, parts do not clash, nothing floats, or the gimbal range is clear. Skip materials and renders (ODYXS-Software).
metadata:
  author: ODYXS
  version: "2.1"
license: MIT
---

# Mechanical design and checks

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. A parts change also opens the checks guide before the model is called done.

| Open this guide only when | Read |
|---|---|
| The task designs or fixes parts: function, sizing, manufacturing, joints, assembly, or spec cards | `parts/GUIDE.md` |
| The task must prove by script that the model holds together: ports, overlaps, clearance, loose parts, or gimbal range | `checks/GUIDE.md` |

Do not open `checks/GUIDE.md` for web UI overlap. That is `ODYXS-Testing`.

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Concept models for visualisation only: no process parameters, no manufacturing, test or firing instructions.
- A model is checked by script, not by eye. Done only at 0 open ends, 0 wrong connections, 0 overlaps.
