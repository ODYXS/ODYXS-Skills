# Gates, build order and rigs

## Build order (one step, then checks, previews, OK)
1. Thrust structure, gimbal block, actuators.
2. Chamber, throat, nozzle and extension, cooling manifolds, stiffener rings.
3. Injector and dome, face pattern seen from below.
4. Turbopump: inducer housing, both pump volutes, turbine housing, exhaust duct.
5. Gas generator with valves and igniter.
6. Main feed lines: tank interface, valves, pumps, injector and jacket, with fittings, bellows and flex at the gimbal.
7. Gas-generator feed, purge and check valves, chill-down, bleed and drain lines.
8. Valves and actuators, sensors on bosses, harness and connectors.
9. Hardware: flange bolts, clamps, brackets, heat shields, insulation.

A line is only built when both its ends have ports. No pipe ends in the air.

## Previews per step
Front, side, 3/4 top, 3/4 bottom and one close-up, joined into one contact sheet before reading it.

## Rigs
- Aim empties at their target **before** adding tracking constraints.
- Gimbal driven by its actuators, limited to the specs' range.
- Shaft, inducer and turbine driven by one `rpm` property.
- Valves driven by their actuators.
- Lines across the gimbal flex through bellows.
- One ignition controller with keyframed properties following the start sequence: valve states, rpm, chamber pressure 0 to 1, nozzle temperature, plume intensity. Visuals read these values.

## Review rounds
A user review with numbered priorities and an acceptance checklist is handled item by item: each item fixed, or answered with why it is wrong engineering, never silently skipped. Stop a long render when a new review arrives.
