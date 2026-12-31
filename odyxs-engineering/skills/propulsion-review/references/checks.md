# Physics checks

SI units. g0 = 9.80665 m/s². Ranges are typical values for a sanity check, not design data. Say which source you use for any range.

| Check | Formula | What passes |
|---|---|---|
| Thrust from flow | F = m_dot · Isp · g0 = m_dot · v_e | matches the project thrust |
| Throat area | A_t = m_dot · c* / p_c | matches the modelled throat diameter |
| Thrust coefficient | F = C_f · p_c · A_t | C_f plausible for the area ratio and ambient pressure |
| Area ratio | eps = A_e / A_t | matches the modelled exit; a high ratio is vacuum only (flow separates at sea level) |
| Mass balance, per propellant | pump outflow = main chamber + gas generator + bleed and purge | closes; overall and chamber O/F both reported |
| Gas generator | fuel-rich; O/F and turbine inlet temperature | in a realistic range for the propellants, reference stated |
| Pump power | P = m_dot · dp / (rho · eta) | per pump |
| Turbine balance | P_turbine = sum of pump powers + losses | closes with stated efficiencies |
| Discharge pressure | p_pump_out > p_c + dp_injector + dp_jacket + dp_valves + dp_lines | yes, for each propellant |
| Inlet head | NPSH_available = (p_inlet - p_vapour) / (rho · g0) | above the assumed required value; inducer present if needed |
| Shaft | one shaft or geared, rpm | consistent with both pumps and the turbine |
| Cooling | jacket start and end, coolant inlet and outlet, throat covered, nozzle extension method | no uncooled section left unflagged |
| Hoop stress | sigma = p · r / t | yield / sigma >= 1.5 |
| Thermal expansion | dL = alpha · L · dT | bellows or flex loop where hot or cryogenic lines are constrained |
| Line diameter | A = m_dot / (rho · v) | liquids typically 5 to 15 m/s, gases higher; mismatches flagged |

## Completeness list
Main fuel and oxidiser valves; gas-generator valves; igniter for chamber and gas generator; purge with check valves where it feeds propellant lines; chill-down and bleed; turbine exhaust path; drains; pressure and temperature sensors on chamber, pump outlets and gas generator; one actuator per gimbal axis.
