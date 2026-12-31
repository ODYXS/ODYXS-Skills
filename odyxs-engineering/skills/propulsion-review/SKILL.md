---
name: propulsion-review
description: >
  Extracts the specs of a rocket engine concept model from what is already built, then checks its
  physics and system with every calculation shown: thrust, mass-flow balance, gas generator,
  turbopump power balance, cooling, hoop stress, line sizing, P&ID, start and shutdown sequences.
  Use for "final physics review", "check the engine physics", "realism check of the engine",
  "revue physique", "vérifie la physique du moteur", "specs du moteur", engine_specs.json. Not for
  geometry clashes (mechanical-model-checks), not for website content about engines.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Propulsion review

The engine is a concept model for visualisation. This skill checks that it is physically coherent. It never gives manufacturing, propellant-handling or test-firing instructions.

Read `../../references/engineering-glossary.md` when the request is in French or mixes languages, and `../../references/lessons.md` before reporting.

## Workflow
1. **Inventory** every part: name, function, parent, inlet and outlet, material, status (complete, simplified, missing). Show it and wait for OK before changing anything.
2. **Specs**: write `engine_specs.json` from the project's own code, parameters, model and reports. Each value records its source (file or part). Cover propellants, cycle, thrust, chamber pressure, chamber and gas-generator O/F, mass flows, throat and exit diameters, expansion ratio, turbopump rpm and pressures, line sizes, materials, gimbal range, start sequence.
3. **Missing values**: derive from the other specs with the physics, show the formula, mark `"derived"`. Real engines are never the source.
4. **Checks**: each with formula, inputs, result and units; each input labelled project, derived or assumption. Formulas in `references/checks.md`: thrust, mass-flow balance, gas generator, turbopump power, cooling, structure, thermal expansion, line sizing (written to `sizing.md`).
5. **System**: P&ID (Mermaid or image) with every line, valve, check valve, pump, turbine, sensor and purge point. Completeness list. Start and shutdown sequence checked against the parts that exist.
6. **Sanity check** against 2 or 3 real gas-generator engines in a table and explain big gaps. Sanity check only.

## Rules
- Never invent a number. A value is from the project, derived with its formula, a labelled typical range, or a listed assumption.
- A mismatch between sources or with a target (for example a line speed above the range) is reported, never hidden. Ask which source wins.
- Say plainly what is simplified or physically impossible.

## Outputs
`engine_specs.json`, parameter sheet, calculations, `sizing.md`, P&ID, sequences, comparison table, assumptions to confirm.

## Defers to
`mechanical-model-checks` (clashes, pipe connectivity), `engineering-part-design` (part-level sizing and spec cards). If one is not installed, continue and say what was not checked.

## Does not redo
Modelling, rendering, website data.
