# B25 HCl — r²SCAN-3c optimization and harmonic frequency report

**Workflow status:** `error`  
Both ORCA jobs completed successfully; the downstream `zpe_from_wavenumber` calculation node failed.

## Key results

| Quantity | Value | Unit | Evidence |
|---|---:|---|---|
| Optimized electronic energy | **−460.777721101922** | Eh | `opt_51700_652959.out`, final energy; `opt_hcl.opt_converged = true` |
| Frequency-job electronic energy | **−460.777721100461** | Eh | `freq_51700_652966.out` |
| Frequency-job enthalpy | **−460.76758679** | Eh | `freq_hcl.enthalpy_eh` |
| Frequency-job Gibbs free energy | **−460.78878772** | Eh | `freq_hcl.gibbs_free_energy_eh` |
| Unique H–Cl harmonic stretch | **2997.87** | cm⁻¹ | `freq_51700_652966.out`, “VIBRATIONAL FREQUENCIES”; mode 5 |
| IR intensity of stretch | **40.21** | km mol⁻¹ | `freq_hcl.ir_spectrum`, mode 5 |
| Molar zero-point energy from ν̃ | **17.931** | kJ mol⁻¹ | Derived below from ν̃ = 2997.87 cm⁻¹ |

The reported stretch is the only nonzero harmonic mode. The five zero-wavenumber modes are consistent with the 3 translations and 2 rotations of a linear diatomic. `imaginary_count = 0`; no imaginary frequency was reported. The frequency scale factor is `1.0`, so the printed wavenumber **2997.87 cm⁻¹** is effectively unscaled.

## Optimized geometry

From `opt_51700_652959.out`, “Final CARTESIAN COORDINATES (ANGSTROEM) following THE OPTIMIZATION HAS CONVERGED”:

- Cl: `(0.000000, 0.000000, −0.002107)` Å
- H: `(0.000000, 0.000000, 1.276707)` Å
- H–Cl distance: **1.278814 Å**

## Zero-point-energy cross-check

Using the reported wavenumber:

\[
E_{\mathrm{ZPE,m}} = \frac{1}{2}hc\tilde{\nu}N_A
\]

with \(\tilde{\nu}=2997.87\ \mathrm{cm^{-1}}\) gives:

\[
E_{\mathrm{ZPE,m}} = 17.931\ \mathrm{kJ\,mol^{-1}}
\]

This is the wavenumber-based cross-check. The saved artifacts do not include a directly quoted ORCA ZPE line, so the value above is derived from the reported harmonic wavenumber.

## Failure record and next step

The workflow error is from the `zpe_from_wavenumber` `calc_expr` node:

```text
0.5 * $(artifacts.hcl_stretch_cm1) * $(settings.cm1_to_kj_mol)
```

It failed with:

```text
invalid syntax (<unknown>, line 1)
```

The `$()`-style expression is not accepted by the expression evaluator. The failed node is preserved in the run log; no ORCA job failed.

**Next debugging step:** explicitly extract/save `hcl_stretch_cm1` from `freq_hcl.vibrations.modes[5].freq_cm1`, then evaluate a valid expression or perform the conversion in a Python/tool node using the literal conversion factor \(0.5 \times 0.011962657\ \mathrm{kJ\,mol^{-1}\,cm}\) per cm⁻¹.

## Evidence gaps

The supplied evidence gives the ORCA input/output file paths (`opt_51700_652959.inp/.out`, `freq_51700_652966.inp/.out`) but not the input text itself. The charge/multiplicity and isotope-mass keywords therefore cannot be independently confirmed from the saved excerpt; the plan records fallback charge 0 and multiplicity 1. Inspecting the saved `.inp` files is required to verify the requested ¹H/³⁵Cl mass specification.