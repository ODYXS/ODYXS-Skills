# Spec card

Store as Blender custom properties on each part, so scripts can build the bill of materials.

| Property | Example form | Source |
|---|---|---|
| `part_number` | `SUBSYSTEM_Part_Number`, fictional | naming rule |
| `material` | alloy name | specs |
| `method` | machined, welded, cast, sheet-formed, printed | design rule |
| `mass_kg` | volume × density | computed; meaningless for solid placeholder volumes, say so |
| `pressure_Pa` | operating pressure, empty if none | specs |
| `temperature_K` | operating temperature, empty if none | specs |
| `status` | complete, simplified | honest flag |

Bill of materials: one row per part number with quantity, material, method, total mass. Compare the mass total with the specs and report the gap.
