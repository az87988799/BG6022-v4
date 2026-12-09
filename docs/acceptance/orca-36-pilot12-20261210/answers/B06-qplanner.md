# B06 — n-Butane trans/gauche single-point energy difference

## Result

| Conformer | Input geometry | ORCA single-point job | Electronic energy / Eh |
|---|---|---:|---:|
| trans (T) | `input/butane_T.xyz` | `sp_27668_652812` | **−158.392169844516** |
| gauche (G) | `input/butane_G.xyz` | `sp_27668_652822` | **−158.391218963344** |

Using the two successful single-point energies:

\[
\Delta E = E(G)-E(T)
= (-158.391218963344)-(-158.392169844516)
\]

\[
\Delta E = +0.000950881172\ \text{Eh}
= +0.596687\ \text{kcal/mol}
= +2.496538\ \text{kJ/mol}
\]

**Reported value: \(E(G)-E(T)=+0.000950881172\) Eh = +0.596687 kcal/mol = +2.496538 kJ/mol.**

The positive sign means the gauche geometry is higher in electronic energy than trans by about **0.60 kcal/mol**. This is a fixed-geometry electronic energy difference only; no thermal, ZPE, or free-energy correction was applied.

## Evidence

- `sp_butane_T.status = "ok"`; energy from `sp_butane_T.energy_eh = -158.392169844516`.
  - Input: `E:\Q-Planner\runs\20261209T184900Z-e8c342867a37\jobs\sp_27668_652812\sp_27668_652812.inp`
  - Output: `E:\Q-Planner\runs\20261209T184900Z-e8c342867a37\jobs\sp_27668_652812\sp_27668_652812.out`
- `sp_butane_G.status = "ok"`; energy from `sp_butane_G.energy_eh = -158.391218963344`.
  - Input: `E:\Q-Planner\runs\20261209T184900Z-e8c342867a37\jobs\sp_27668_652822\sp_27668_652822.inp`
  - Output: `E:\Q-Planner\runs\20261209T184900Z-e8c342867a37\jobs\sp_27668_652822\sp_27668_652822.out`
- Both structures loaded as 14-atom C4H10 geometries; coordinates are in Å in the input XYZ files.
- Saved workflow reports:
  - `runtime_reports\orchestrator_20261209T184945Z_20261209T184924Z.json`
  - `runtime_reports\orchestrator_20261209T184945Z_20261209T184924Z.md`

## Failure / debugging note

The overall workflow status is `error`, but the two ORCA single-point jobs themselves succeeded. The failures are in the post-processing arithmetic nodes:

- `calc_delta_E_eh.status = "error"` — `invalid syntax (<unknown>, line 1)`
- `calc_delta_E_kcal.status = "error"` — `invalid syntax (<unknown>, line 1)`
- `calc_delta_E_kj.status = "error"` — `invalid syntax (<unknown>, line 1)`

The failing expressions contained unresolved templating such as:

```text
($(artifacts.E_G_eh)) - ($(artifacts.E_T_eh))
```

The ΔE values above were therefore derived manually from the two successful `energy_eh` fields, not from the failed arithmetic nodes.

Next debugging step: fix the workflow expression binding so the delta nodes reference the resolved artifact fields directly, then rerun the arithmetic step. Also verify the ORCA `.out` files contain the intended method, charge `0`, and multiplicity `1` lines; the quoted evidence confirms successful single-point energies but does not show those input keywords directly.