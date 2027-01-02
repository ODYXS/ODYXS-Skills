> Guide of `ODYXS-Mechanical`. This file is not a skill and does not trigger on its own.
>
> **Open when** the task designs or fixes mechanical concept parts: function, sizing, manufacturing method, joints, assembly, spec cards, or a bill of materials.
>
> **Skip when** the task is only a script check of an existing model, or materials and lighting.
>
> **Also open** `checks/GUIDE.md` after the parts change, before calling the model done.


# Engineering part design

Scope is visual and logical plausibility of a concept model. No process parameters, no manufacturing or test instructions.

Read `../../../references/engineering-glossary.md` for terms and `../../../references/lessons.md` before changing joints.

## Rules
- **Function**: every part has a job and matches the P&ID. No decorative parts.
- **Sizing from the specs**: diameters from flow, wall thickness from pressure with safety factor >= 1.5, bolts sized for the flange load, a sensible bolt count, wrench clearance.
- **Manufacturing logic**: each part reads as machined, welded, cast, sheet-formed or 3D printed, with details that fit (weld preps, raised-face flanges with seal grooves, chamfers, fillets, sensor bosses, threads).
- **Joints**:
  - Check weldability before calling a joint welded (7075 aluminium is not fusion-weldable; 6061 is).
  - A welded joint joins the same alloy family. Otherwise bolt it, with a galvanic isolator between dissimilar metals, or show a bimetallic transition joint.
  - Compare the joint face size with tube diameter plus bead before adding a weld.
  - No part pokes through another: saddle-cut the tube end, or use an end fitting and bracket.
- **Assembly**: every part can be installed and removed in a logical order, tools reach every bolt, nothing floats, every part is held by a flange, bracket or weld. Matching flanges share bolt circle, count and diameter, with a seal.
- **Thermal**: hot parts separated or shielded from cryogenic parts and electronics.
- **Spec card** per part (`references/spec-card.md`); check total mass against the specs.
- An illogical part in the existing model is fixed and listed, never copied.

## Outputs
`sizing.md` updates, spec cards, bill of materials, assembly order, list of illogical parts fixed.

## Defers to
`ODYXS-Propulsion-Review` (specs and sizing inputs), `ODYXS-Software` (`blender/`) (build: how to model it). If one is not installed, continue and say what was not checked.

## Does not redo
Physics balance, clash checks, materials look.
