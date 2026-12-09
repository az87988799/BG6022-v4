# Acetic Acid: Gas-Phase vs CPCM(Water) Single Points (r²SCAN-3c)

**Workflow status:** `error` — both ORCA single-point calculations succeeded; the downstream arithmetic nodes failed.

## Requested Energy Difference

| Quantity | Value | Unit | Evidence |
|---|---:|---|---|
| \(E_{\text{gas}}\) | **-229.037535297812** | Eh | `sp_43384_650910.out`, artifact `sp_gas.energy_eh` |
| \(E_{\text{water, CPCM}}\) | **-229.050818341870** | Eh | `sp_43384_650918.out`, artifact `sp_water_cpcm.energy_eh` |
| \(\Delta E = E_{\text{water}} - E_{\text{gas}}\) | **-0.013283044058** | Eh | Derived from the two energies above |
| \(\Delta E\) | **-8.33524** | kcal/mol | Derived using 627.509474 kcal·mol⁻¹·Eh⁻¹ |

**Requested result:**  
\[
E(\text{water}) - E(\text{gas}) = \mathbf{-0.013283044058\ Eh} = \mathbf{-8.33524\ kcal/mol}
\]

The negative sign means the CPCM(water) single-point electronic energy is lower than the gas-phase value by about **8.335 kcal/mol**. This is an electronic energy difference, **not a free energy \((\Delta G)\)**.

## Calculation Records

- Geometry input: `input/acetic_acid.xyz`, 8 atoms. The same loaded `acetic_acid` geometry was used for both single points; no geometry optimization is recorded.
- Gas-phase ORCA job:
  - Input: `E:\Q-Planner\runs\20261209T181725Z-2c8a21150cef\jobs\sp_43384_650910\sp_43384_650910.inp`
  - Output: `...\sp_43384_650910.out`
- CPCM(water) ORCA job:
  - Input: `E:\Q-Planner\runs\20261209T181725Z-2c8a21150cef\jobs\sp_43384_650918\sp_43384_650918.inp`
  - Output: `...\sp_43384_650918.out`
- Charge/multiplicity: requested as charge 0, multiplicity 1. The geometry loader recorded `q=None, mult=None`, with fallback defaults of charge 0 and multiplicity 1.

## Failure and Debugging

The ORCA calculations themselves completed successfully. The workflow error came only from the expression nodes:

- `delta_e_eh` failed with:  
  `invalid syntax (<unknown>, line 1)`  
  Expression: `$(artifacts.E_water_eh) - $(artifacts.E_gas_eh)`
- `delta_e_kcal_mol` failed similarly:  
  `invalid syntax (<unknown>, line 1)`  
  Expression: `$(artifacts.dE_eh) * 627.509474`

**Next debugging step:** correct the calculator expression syntax and artifact references, e.g. use the workflow’s supported expression format rather than shell-style `$(...)`, and consistently reference the saved artifact key (`dE_eh` vs `delta_e_eh`). Only the failed `calc_expr` nodes need rerunning; the two ORCA jobs do not need to be repeated.

## Additional Parsed Values

| Property | Gas phase | CPCM(water) |
|---|---:|---:|
| Dipole moment / D | 2.061188955 | 2.679130134 |
| HOMO–LUMO gap / eV | 5.2595 | 5.4595 |

These are ancillary parsed output values and are not part of the requested \(\Delta E\).