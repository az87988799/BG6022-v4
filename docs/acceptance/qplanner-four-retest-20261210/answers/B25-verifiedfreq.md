# HCl (¹H³⁵Cl) — r²SCAN-3c Optimization, Harmonic Stretch, and ZPE

## Status
All workflow nodes completed successfully (`status: ok`). Two ORCA jobs were run: geometry optimization and harmonic frequency, within the allowed limit of three ORCA calculations. No imaginary frequencies were found (`imaginary_count = 0`), and the optimization converged.

## Key results

| Quantity | Value | Unit | Source |
|---|---:|---|---|
| Optimized electronic energy | **−460.777721101922** | Eh | `opt_d49d04bb85d54c7f9a9c870fa06f993a.out` — final energy |
| Frequency-job electronic energy | **−460.777721100461** | Eh | `freq_fcb3fdce726443dca3263e6064ce5946.out` |
| Gibbs free energy | **−460.78876638** | Eh | frequency output |
| Enthalpy | **−460.76758491** | Eh | frequency output |
| Single internal stretch, mode 5 | **2998.69** | cm⁻¹ | `VIBRATIONAL FREQUENCIES` |
| Frequency scale factor | **1.0** | — | parsed result; therefore wavenumber is unscaled/printed |
| Harmonic ZPE, native ORCA value | **0.00683153** | Eh | `Zero point energy` in frequency output |
| Harmonic ZPE, native conversion | **17.93617954** | kJ/mol | from native Eh |
| ZPE recomputed from 2998.69 cm⁻¹ | **17.93614931** | kJ/mol | from printed wavenumber |
| ZPE conversion factor | **0.005981328281934851** | kJ mol⁻¹ per cm⁻¹ | ½hcN_A |

The only nonzero harmonic mode is mode 5 at **2998.69 cm⁻¹**. Modes 0–4 are zero-wavenumber translations/rotations for this linear diatomic. The normal-mode displacement is dominantly on H along the molecular axis, consistent with the HCl stretch. IR intensity is 40.23 km/mol (not requested).

## ZPE cross-check
Using the printed harmonic wavenumber:

\[
\tilde\nu = 2998.69\ \mathrm{cm^{-1}}
\]

\[
ZPE = \frac{1}{2}hcN_A\tilde\nu
= 2998.69 \times 0.005981328281934851
= \mathbf{17.93614931\ kJ/mol}
\]

The native ORCA ZPE is **0.00683153 Eh = 17.93617954 kJ/mol**. Difference:

\[
17.93614931 - 17.93617954 = -0.0000302\ \mathrm{kJ/mol}
\]

This is well within the reported rounding bound of **0.00019257 kJ/mol**, so the ZPE derived from the wavenumber is consistent with the native ORCA ZPE (`consistent: true`).

## Optimized geometry
Final Cartesian coordinates, atom order **Cl[0], H[1]**, in Å:

```text
Cl  0.000000  0.000000  -0.002107
H   0.000000  0.000000   1.276707
```

Implied HCl bond length: **1.278814 Å**. Source: `Final CARTESIAN COORDINATES (ANGSTROEM)` after `THE OPTIMIZATION HAS CONVERGED` in the optimization output.

## Isotope specification
The frequency `.hess` record confirms the requested isotope masses:

| Atom | Element | Mass number | Requested mass / u | Observed mass / u |
|---|---|---:|---:|---:|
| 1 | Cl | 35 | 34.96885268 | 34.96885 |
| 2 | H | 1 | 1.007825032 | 1.00783 |

`isotope_masses.verified = true`. Charge = 0 and multiplicity = 1 were used for the optimization.

## File provenance
- Optimization input: `E:\Q-Planner\runs\20261209T194927Z-fc9b64fdd553\jobs\opt_d49d04bb85d54c7f9a9c870fa06f993a\opt_d49d04bb85d54c7f9a9c870fa06f993a.inp`
- Optimization output: `E:\Q-Planner\runs\20261209T194927Z-fc9b64fdd553\jobs\opt_d49d04bb85d54c7f9a9c870fa06f993a\opt_d49d04bb85d54c7f9a9c870fa06f993a.out`
- Frequency input: `E:\Q-Planner\runs\20261209T194927Z-fc9b64fdd553\jobs\freq_fcb3fdce726443dca3263e6064ce5946\freq_fcb3fdce726443dca3263e6064ce5946.inp`
- Frequency output: `E:\Q-Planner\runs\20261209T194927Z-fc9b64fdd553\jobs\freq_fcb3fdce726443dca3263e6064ce5946\freq_fcb3fdce726443dca3263e6064ce5946.out`
- Hessian/isotope record: `...\freq_fcb3fdce726443dca3263e6064ce5946.hess`

## Failures / notes
No failures or errors occurred. No imaginary frequencies were present. If independently reproducing the result, inspect the `VIBRATIONAL FREQUENCIES` and `Zero point energy` sections of the frequency output; no further debugging is indicated by this run.