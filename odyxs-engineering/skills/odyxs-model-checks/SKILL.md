---
name: odyxs-model-checks
description: >
  Proves by script that a 3D mechanical model holds together: pipes end on ports, nothing
  overlaps, clearances are met, nothing floats, also across the gimbal range. Includes Blender
  check scripts. Use for "pipes don't connect", "tuyaux qui ne sont pas connectés", "tuyaux qui se
  chevauchent", "clash detection", "collision entre pièces", "purge line clash", "pièces qui
  flottent", "check the gimbal range", port checks on 3D geometry. Not for web UI overlap
  (odyxs-overlay-guard) or browser QA (odyxs-viewport-qa).
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Mechanical model checks

A model is checked by script, not by eye. Done only at **0 open ends, 0 wrong connections, 0 overlaps**.

Read `../../references/lessons.md` first. Terms: `../../references/engineering-glossary.md`.

## Rules
- **Ports first**: every inlet and outlet is an empty at the exact connection point, its local +Z along the flow axis, with diameter and fluid. Model ports before routing lines.
- **Pipe ends**: within 0.5 mm of a port, axis within 1°, same outer diameter, through a real fitting (flange, B-nut, weld, bellows). No open ends, stopping short, sinking into a part, or diameter jumps without a reducer.
- **After any auto-routing**, check end position and direction at every port.
- **Junctions** are modelled tees, Ys or manifolds with their own ports.
- **Connection graph** from the ports equals the P&ID: every line exists, joins the right two ends, carries the right fluid, nothing extra.
- **Overlaps**: BVH test between every pipe and every other object, and each pipe with itself. Contact only at a pipe's own ports and inside its clamps. Parts clash only between different rigid bodies.
- **Clearance**: at least max(2 × larger outer diameter, 10 mm) unless the lines share a clamp; extra or shielding between hot and cryogenic lines. If the project keeps reference positions, report instead of enforce, and say so.
- **Motion**: repeat at each gimbal limit, the four diagonals and mid-travel. Derive the pivot from the bearing geometry and print it.
- **Loose parts**: list floating groups inside each body. Check nothing cuts into main structure, even within one body. Check protrusion of hidden fittings. Skip paint and marking meshes.
- **Mesh**: no non-manifold geometry where it matters, outward normals, no stray vertices, scale applied.

## Scripts
Copy `scripts/check_clash.py` and `scripts/check_pipes.py` into the project (same folder).

```
blender -b engine.blend --python-exit-code 1 -P check_clash.py -- --controller GIMBAL_Controller --max-deg 5
blender -b engine.blend --python-exit-code 1 -P check_pipes.py -- --pid pid.json --controller GIMBAL_Controller --max-deg 5
```

Both exit 1 on failure. Conventions the model must follow:

| Object | Convention |
|---|---|
| Part (mesh) | custom property `body`: rigid body name. Joints inside one body are not clashes |
| Paint, markings | custom property `paint` = 1: ignored |
| Reference meshes | keep them hidden from render: ignored |
| Port | empty named `PORT_*`, +Z pointing out of the part into the line; `diameter_m`, `fluid` |
| Pipe | bevelled **curve** (Bezier or poly) with `start_port`, `end_port`, `fluid`; optional `clamp` (same value = shared clamp) |
| Clamp mesh | custom property `clamps`: comma-separated pipe names it may touch |
| Gimbal | controller object with `pitch_deg` and `yaw_deg` |
| `pid.json` | `[{"start": "PORT_A", "end": "PORT_B", "fluid": "LOX"}]` |

Limits: clearance is measured from mesh vertices (keep lines and nearby parts finely subdivided); enclosed or flush penetrations are caught only on closed meshes and only by check_clash.py; NURBS splines are rejected. Check close-up renders too.

## Report
`pipe | start port | end port | diameter | fluid | length | min clearance | pass/fail`, then the clash list with both names, location, depth where measurable, and fix. Close-up renders of key joints go to `odyxs-technical-render`, which checks the shot shows the joint.

## Defers to
`odyxs-propulsion-review` (the P&ID). `odyxs-core:odyxs-debugging` for a defect that survives two fixes.

## Does not redo
Physics, part design, rendering.
