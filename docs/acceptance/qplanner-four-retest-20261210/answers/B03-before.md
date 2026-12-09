# B03 Benzene Static Polarizability — Run Report

**Run ID:** `20261209T184817Z`  
**Status:** **error**  
**Requested:** static polarizability of benzene, PBE0/def2-SVP, fixed geometry, charge 0, multiplicity 1.

## Bottom line

The requested polarizability components were **not obtained**. The workflow completed one ORCA single-point job, but the downstream polarizability/plane-analysis step failed because no `alpha_tensor_au` artifact was produced. Therefore no numerical values are available for:

- in-plane component 1,
- in-plane component 2,
- out-of-plane component,
- isotropic average,
- plane normal or normal deviation.

The successful ORCA job did provide energy, dipole moment, and HOMO–LUMO gap.

## Successful calculation evidence

ORCA job label: `sp_8928_652744`  
Input: `E:\Q-Planner\runs\20261209T184722Z-46180d3f93e8\jobs\sp_8928_652744\sp_8928_652744.inp`  
Output: `E:\Q-Planner\runs\20261209T184722Z-46180d3f93e8\jobs\sp_8928_652744\sp_8928_652744.out`

| Quantity | Value | Source |
|---|---:|---|
| SCF energy | **−231.801919830457 Eh** | `sp_polar_benzene.energy_eh` |
| Dipole moment magnitude | **3.016 × 10⁻⁶ Debye** | `DIPOLE MOMENT / Total Dipole Moment, Magnitude (Debye)` |
| Dipole vector | `[-5.25e-07, -8e-08, -1.061e-06] au` | ORCA Cartesian X,Y,Z in printed nuclear coordinate frame |
| HOMO–LUMO gap | **7.13 eV** | `sp_polar_benzene.homo_lumo_gap_ev` |

The near-zero dipole moment is consistent with the symmetric benzene structure, but this is an interpretation; the measured value is the dipole magnitude above.

## Geometry and charge/multiplicity notes

- 12 atoms loaded: C[0–5], H[6–11].
- Input coordinates from `input/benzene.xyz`, in Å.
- Carbon z-coordinates span approximately **−0.015240 to +0.015241 Å**; hydrogen z-coordinates span **−0.027033 to +0.027033 Å**. The input is therefore nearly planar, but the fitted plane/normal was not actually computed.
- The loaded geometry metadata shows `q=None, mult=None`; workflow defaults are charge 0, multiplicity 1.
- The provided evidence excerpt does not include the ORCA method/basis echo, so the requested PBE0/def2-SVP level cannot be independently verified from the excerpt alone.

## Failed polarizability and plane-normal step

Node `derive_plane_and_components` failed with:

```text
missing artifacts: ['alpha_tensor_au']
```

Because of this, the planned outputs `alpha_in_plane_1_au`, `alpha_in_plane_2_au`, `alpha_out_of_plane_au`, `plane_normal_unit`, `normal_deviation_deg`, and `max_ring_z_dev_angstrom` were not produced.

The subsequent `alpha_isotropic` node also failed:

```text
invalid syntax (<unknown>, line 1)
```

Its expression still contained unresolved placeholders:

```text
($(artifacts.alpha_in_plane_1_au) + $(artifacts.alpha_in_plane_2_au) + $(artifacts.alpha_out_of_plane_au)) / 3
```

and its `inputs` field was empty.

The successful ORCA node used the tool `run_sp_energy`; its recorded artifacts contain energy, dipole, charges, and gap, but no polarizability tensor.

## How the plane normal should be determined

This was the intended procedure, but it was **not executed successfully**:

1. Take the six carbon coordinates from `input/benzene.xyz`.
2. Compute the centroid and the covariance matrix of those coordinates.
3. The plane normal is the eigenvector corresponding to the smallest eigenvalue, equivalently the smallest singular vector from SVD of the centered carbon coordinates.
4. Normalize the normal vector and choose a consistent sign convention, e.g. positive z.
5. With the static polarizability tensor \(\boldsymbol{\alpha}\), compute:
   - out-of-plane: \(\alpha_{\perp} = \mathbf{n}^T \boldsymbol{\alpha} \mathbf{n}\);
   - two in-plane components using two orthonormal vectors \(\mathbf{u}, \mathbf{v}\) perpendicular to \(\mathbf{n}\): \(\alpha_{\parallel,1} = \mathbf{u}^T \boldsymbol{\alpha} \mathbf{u}\), \(\alpha_{\parallel,2} = \mathbf{v}^T \boldsymbol{\alpha} \mathbf{v}\).

No numerical values from this procedure are present in the run evidence.

## Suggested next debugging step

1. Inspect `sp_8928_652744.out` for an ORCA polarizability tensor block. If absent, the job did not request static polarizability.
2. Run the second ORCA job with an explicit polarizability/CP-SCF request appropriate to the installed ORCA version, e.g. `%elprop Polar 1` where supported, at PBE0/def2-SVP, charge 0, multiplicity 1, fixed geometry.
3. Add or repair the extractor so `alpha_tensor_au` is saved before `derive_plane_and_components`.
4. Fix `alpha_isotropic` to use resolved numeric inputs rather than literal `$(artifacts...)` placeholders.

Only **1 of the allowed 3 ORCA calculations** was used in this run.