# Report — Acetate anion (CH₃COO⁻): gas phase vs CPCM(water) single points, r²SCAN-3c

**Run id:** 20261209T193459Z · **Workflow status:** `error` (post-processing nodes only; both SCF jobs succeeded) · **Total wall time:** ~15 s · **ORCA jobs used:** 2 of 3 allowed

## System and settings (as requested)
- Input geometry: `input/acetate.xyz`, 7 atoms (C 0–1, O 2–3, H 4–6), Cartesian coordinates in Å — loaded intact (`load_acetate_xyz.geometry_xyz`, status `ok`).
- Charge **−1**, multiplicity **1** (doublet? no — singlet, closed-shell), method **r²SCAN-3c**, single points on the *same, unrelaxed* geometry (no optimization performed).
- Resources per job: 1 core, MaxCore 192 MB.

## Single-point energies (raw output evidence)

| Step | Job label | E (Eh) | File (input / output) |
|---|---|---|---|
| Gas phase | `sp_59ef6367…` | **−228.467643976704** | `…\jobs\sp_59ef6367b6de410882ba0290d1f7ebb4\sp_59ef6367b6de410882ba0290d1f7ebb4.inp` / `.out` |
| CPCM(water) | `sp_700d819b…` | **−228.582919163520** | `…\jobs\sp_700d819b847d4fd88bdae441470f1c9a\sp_700d819b847d4fd88bdae441470f1c9a.inp` / `.out` |

(root: `E:\Q-Planner\runs\20261209T193434Z-7376e43b7456\`)

## Solvation electronic-energy change
Derived arithmetically from the two tabulated energies above (the workflow's own expression nodes failed — see below):

- ΔE = E(water) − E(gas) = **−0.115275187 Eh** (≈ **−72.34 kcal/mol**, ≈ −302.7 kJ/mol)

Interpretation: the CPCM continuum stabilizes the anion by ~0.115 Eh relative to vacuum; the value is an *electronic* energy difference only (no ZPVE, thermal, or non-electrostatic corrections beyond what CPCM/r²SCAN-3c includes). Negative sign = water lowers the energy, as expected for an anion.

## Reported charge and multiplicity
- Requested and used: **q = −1, mult = 1**.
- **Provenance caveat:** the loaded geometry record itself reports `q=None, mult=None` (`acetate_anion`), and the runner's documented fallback default is `charge=0, mult=1`. The −1/1 values appear only in the task specification, not in a structured evidence field. Confirm the `* xyz -1 1` (or `%moinp`) charge/mult line directly in the two `.inp` files before publishing.

## Other printed properties (same outputs, for reference)
| Property | Gas | CPCM(water) |
|---|---|---|
| Dipole moment (Debye) | 4.0605 | 5.7478 |
| Dipole vector (Debye, ORCA Cartesian frame) | (−3.9405, 0.5320, 0.8227) | (−5.5704, 0.7622, 1.1945) |
| HOMO energy (eV) | 0.9641 (idx 15, occ 2.0) | −4.7427 |
| LUMO energy (eV) | 5.6958 (idx 16, occ 0.0) | 0.4299 |
| HOMO–LUMO gap (eV) | 4.7317 | 5.1726 |

Source string for orbitals/dipole: "ORBITAL ENERGIES" and "DIPOLE MOMENT / Total Dipole Moment" blocks of the respective `.out` files. Note the very large (~5.7 eV) downshift of the HOMO on going to CPCM — a common artifact of continuum embedding of anions with KS orbital energies; do not read it as a physical ionization energy. Mulliken charges (both jobs) are also recorded, e.g. O indices 2/3: gas −0.4640/−0.5584 → water −0.5109/−0.6392.

## Failure / error (must be reported)
Both post-processing expression nodes failed with the **same** error:

```
delta_E_eh_node:   "input 'E_water_eh' not found at path '$(artifacts.E_water_eh)'"   (expr: E_water_eh - E_gas_eh)
delta_E_kcal_node: "input 'E_water_eh' not found at path '$(artifacts.E_water_eh)'"   (expr: (E_water_eh - E_gas_eh) * 627.5094740631)
```

Cause: the plan declares `artifacts_to_save: [E_gas_eh, E_water_eh, delta_E_eh, delta_E_kcal_mol]`, but the expression nodes reference `$(artifacts.E_water_eh)`/`$(artifacts.E_gas_eh)`, which were never materialized as artifacts — only as node fields `sp_gas.energy_eh` and `sp_water_cpcm.energy_eh`. The ΔE values above were therefore computed manually, not by the workflow.

**Next debugging step:** either (a) point the expressions at the node outputs (`sp_water_cpcm.energy_eh - sp_gas.energy_eh`), or (b) add explicit artifact-export nodes that emit `E_gas_eh` and `E_water_eh` before the two `calc_expr` nodes, then re-run only the two expression nodes (no additional ORCA job needed; both SCF outputs are already on disk).

## Records retained
- Inputs/outputs for both successful ORCA jobs (paths above; `.inp` + `.out` preserved).
- Orchestrator report: `runtime_reports\orchestrator_20261209T193514Z_20261209T193459Z.json` and `.md`.
- Failure records: node log entries `delta_E_eh_node` and `delta_E_kcal_node` (status `error`, duration 0 ms) in the run log tail.
- No calculation was abandoned or crashed at the ORCA level; the error is confined to workflow bookkeeping.