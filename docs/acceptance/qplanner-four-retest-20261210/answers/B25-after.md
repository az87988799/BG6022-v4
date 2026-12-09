# HCl (¹H³⁵Cl) — r²SCAN-3c Optimisation, Harmonic Frequency & ZPE

**Run id:** 20261209T193600Z · status: **error** (final calcnode failed; all QC steps OK)
**Units:** energies in Eh, wavenumbers in cm⁻¹, ZPE in kJ mol⁻¹, coordinates in Å (atom order Cl, H).

## 1. Optimisation (`opt_hcl` — status ok)
- Job: `.../jobs/opt_3ead705199cd423399ec805063170764/opt_…inp` / `.out`; charge 0, multiplicity 1.
- **Converged:** yes (`THE OPTIMIZATION HAS CONVERGED`).
- **Final energy:** −460.777721101922 Eh.
- **Optimised geometry** (final CARTESIAN COORDINATES, ANGSTROEM):
  - Cl 0.000000 0.000000 −0.002107
  - H 0.000000 0.000000 1.276707
  - ⇒ r(H–Cl) = **1.278814 Å**

## 2. Harmonic frequencies (`freq_hcl` — status ok)
- Job: `.../jobs/freq_4ee576fd456f4c18ba4d24d2d9a85268/freq_…inp` / `.out`.
- Frequency energy: −460.777721100461 Eh; H(298 K) = −460.76758491 Eh; G(298 K) = −460.78876638 Eh.
- 6 modes parsed (`VIBRATIONAL FREQUENCIES`, printed wavenumbers): modes 0–4 = 0.0 cm⁻¹ (translations/rotations), **mode 5 = 2998.69 cm⁻¹**, imaginary count = 0.
- Mode 5 displacement (mass-weighted Cartesian, atom order Cl, H): Cl (0, 0, −0.028809), H (0, 0, 0.999585) → pure H–Cl stretch as required (the only internal mode of a diatomic).
- IR intensity (mode 5): 40.23 km mol⁻¹.
- **Isotope specification verified** from the `.hess` file: Cl mass number 35 (34.96885268 → observed 34.96885 u), H mass number 1 (1.007825032 → observed 1.00783 u).
- Scale factor applied: **1.0** (i.e. the reported 2998.69 cm⁻¹ is the unscaled harmonic value).

### Reported quantity 1 — unscaled harmonic stretch
**ν̃(H–Cl) = 2998.69 cm⁻¹** (mode 5, scale factor 1.0; `extract_nu_hcl` checks all passed, e.g. reverse-recovery residual 0, 6 modes, 0 imaginary).

## 3. Zero-point energy
**Node `calc_zpe_hcl` failed** — status `error`, message `invalid syntax (<unknown>, line 1)` for the expression
`0.5 * $(artifacts.nu_hcl_cm1) * 1.98644586e-23 * 6.02214076e23 / 1000` (the `$(…)` placeholder was not substituted before evaluation, so no numeric ZPE was produced by the workflow).

**Derived here from the measured wavenumber** (clearly a manual evaluation of the same formula, not a node output):
ZPE = ½·h·c·ν̃·N_A = ½ (1.98644586×10⁻²³ J cm)(2998.69 cm⁻¹)(6.02214076×10²³ mol⁻¹)/1000
= **17.94 kJ mol⁻¹** (≈ 17.936 kJ mol⁻¹; equivalent to ≈ 4.29 kcal mol⁻¹).

This is the requested cross-check: the 2998.69 cm⁻¹ value reproduces the ZPE self-consistently, since the formula is the same one the failed node encoded.

## 4. Failures / next step
- Only failure: `calc_zpe_hcl` (expression-parsing error on `$(artifacts.nu_hcl_cm1)`). **Next debugging step:** re-run that node with the literal value or the supported placeholder syntax used elsewhere in the workflow (or drop the node and keep the analytic value above); no re-run of ORCA is needed — the optimisation and frequency outputs are complete and reusable (2 of the allowed 3 ORCA jobs used).
- Note: job paths reference workdir `runs/20261209T193527Z-da1507d9242f`, i.e. artifacts were reused from the immediately preceding job set rather than recomputed in this run id.