# Lessons from a concept-engine build

| Mistake | Cause | Rule |
|---|---|---|
| Pipes ended crooked or short | Path optimiser moved approach points; trim pass treated struts as walls | After auto-routing, check end position and direction at every port |
| Lines had nothing to connect to | Lines aimed at part centres | Model ports first |
| Gimbal check used a pivot a few cm off | Pivot taken from one part's bounding box | Derive pivots from the bearing geometry and print them |
| "Welded" 7075 frame | Alloy chosen for looks | Check weldability before calling a joint welded |
| Aluminium brackets "welded" to stainless tubes | Materials changed part by part | Same alloy family, else bolted with an isolator |
| Lug stuck out and looked like a sticker | Box size not checked against the ring | Check protrusion of hidden fittings; suspect geometry before textures |
| Weld bead fanned past the ring | Bead wider than the face | Compare joint face with tube diameter plus bead |
| Actuator rods tilted at rest | Tracking constraint on unaligned empties | Aim empties first, then constrain |
| Threads floating above nuts | Head detail applied to every star prism | New detail options default to off |
| Blender window showed nothing | Build ran in the background, the open window was another instance | Say which instance holds the model; open the saved file |
| Add-on missing in Blender | Sandboxed app redirects `%APPDATA%` | Load add-ons by script from the project folder |
| Long renders wasted | A new review arrived during an old 4K render | Test render first; full renders only when asked |
| Joint close-up showed nothing | Camera not checked | Look at every verification shot |
| Usage estimate was a guess | No measured rate | Read real usage and say the estimate is rough |
