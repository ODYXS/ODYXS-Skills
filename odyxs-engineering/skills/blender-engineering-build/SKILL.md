---
name: blender-engineering-build
description: >
  Rebuilds an existing 3D model in Blender at engineering quality with one parametric bpy script,
  in gated steps with checks and previews. Use for "rebuild in Blender", "reconstruis dans
  Blender", "importe le .glb", "étape par étape dans Blender", Blender MCP, a parametric
  build_engine.py, rigging a gimbal, turbopump or valves. Not for web 3D (three.js) unless Blender
  is asked for, not for materials and lighting (technical-render).
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Blender engineering build

Gates, build order, rigs and ignition controller: `references/gates.md`. Terms: `../../references/engineering-glossary.md`. Read `../../references/lessons.md` before step 1.

## Start
1. Drive Blender through Blender MCP if installed, else `blender --background --python <script>`. Target 4.2 LTS or newer and run the scripts on that version before claiming it. Say which instance holds the model and open the saved file. If the app redirects `%APPDATA%`, load add-ons by script from the project folder.
2. Ask at most 4 questions, each with a default (render engine, resolution and frame rate, look, ignition length), propose a plan, wait.

## Rules
- **Reference**: export the existing model to `.glb` keeping names, hierarchy and scale; import into a locked, hidden or see-through collection `REF_Existing_GLB`. Every part is new geometry on top of it, never a smoothed or subdivided import. Measure reference parts by script into `PARAMS`; list differences with specs, P&ID and bill of materials in `MISMATCHES.md` and ask which wins. Keep the reference for one old-vs-new render.
- **Scale**: metric, 1 unit = 1 m, scale applied, origin at the gimbal point, +Z up the thrust axis.
- **One script**: `build_engine.py`, all dimensions in one `PARAMS` dict; rerunning rebuilds everything.
- **Geometry**: revolved profiles for chamber, nozzle and manifolds; bell from the real contour (converging section, throat, parabolic Rao bell from expansion ratio and exit diameter); bevelled curves for lines; booleans clean and applied.
- **Names**: `SUBSYSTEM_Part_Number` matching the P&ID; one collection per subsystem (Combustion, Turbopump, GasGenerator, FeedLines, Purge, Structure_Gimbal, Avionics_Sensors, Hardware).
- **Repeated hardware**: linked duplicates or Geometry Nodes instances.
- **Detail**: bevel about 0.5 mm, 3 segments, hardened normals; small explicit bevels on thin parts to avoid zero-area faces. New detail options default to off.
- **Set the check properties** (`body`, ports, pipe ends) as parts are created, so `mechanical-model-checks` can run at every step.
- **Cost**: say when a usage estimate is rough, read real usage when possible, respect the user's usage limit. Commands over 10 minutes run in the background.

## After each step
Run `mechanical-model-checks`, a size diff against the reference, quick previews, then **wait for OK**.

## Outputs
`.blend`, `build_engine.py`, `MISMATCHES.md`, per-step check reports and previews.

## Defers to
`propulsion-review` (specs), `engineering-part-design` (part rules), `mechanical-model-checks` (checks), `technical-render` (look and renders), `odyxs-extras:mcp-developer` only if an MCP server itself must be built or fixed.

## Does not redo
Physics, clash logic, materials and lighting.
