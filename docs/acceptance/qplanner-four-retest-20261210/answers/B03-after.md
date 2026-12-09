# Benzene static polarizability — PBE0/def2-SVP

## Calculation record
- Geometry: `input/benzene.xyz`, 12 atoms, fixed geometry; atom order **C0–C5, H6–H11**; coordinates in Å.
- Charge/multiplicity: **0 / 1** (loaded geometry had `q=None, mult=None`; tool defaults 0/1 were applied).
- One ORCA single-point static-response job was run; **no failed ORCA jobs**. Resource use: 1 core, `MaxCore 192 MB`; wall time ≈ **20.8 s**.
- Run ID: `20261209T193332Z`; job label: `sp_d0c5b38291964567b83bf3e9e8734bff`.
- ORCA input:  
  `E:\Q-Planner\runs\20261209T193310Z-b63653461bb7\jobs\sp_d0c5b38291964567b83bf3e9e8734bff\sp_d0c5b38291964567b83bf3e9e8734bff.inp`
- ORCA output:  
  `E:\Q-Planner\runs\20261209T193310Z-b63653461bb7\jobs\sp_d0c5b38291964567b83bf3e9e8734bff\sp_d0c5b38291964567b83bf3e9e8734bff.out`

Raw polarizability source: output section **`STATIC POLARIZABILITY TENSOR (Dipole/Dipole)`**. The frame is the ORCA Cartesian X,Y,Z frame of the printed nuclear coordinates.

## Raw static polarizability tensor
From the ORCA output, in atomic units:

\[
\alpha_{\rm Cartesian} =
\begin{pmatrix}
72.671721379 & 0.003930126 & 0.1040598\\
0.003930126 & 72.67471362 & -0.482286905\\
0.1040598 & -0.482286905 & 27.915718878
\end{pmatrix}\ \text{a.u.}
\]

## In-plane and out-of-plane components
The workflow projected the Cartesian tensor onto the least-squares molecular plane and its normal, then diagonalized the 2×2 in-plane block. Values below are from artifact `benzene_polarizability_plane`.

| Component | Direction | Value (a.u.) | Value (Å³, derived) |
|---|---|---:|---:|
| In-plane 1 | `e1 = [-0.953032763, 0.302818060, -0.005456569]` | **72.671071** | **10.7687** |
| In-plane 2 | `e2 = [-0.302858380, -0.952987910, 0.009531246]` | **72.680802** | **10.7702** |
| Out-of-plane | `n = [-0.002313811, 0.010736157, 0.999939689]` | **27.910281** | **4.13588** |

Conversion used: **1 a.u. = 0.1481847 Å³**. The Å³ entries are derived from the raw a.u. values.

The two in-plane components are nearly degenerate; the out-of-plane component is substantially smaller, as expected for a planar aromatic molecule.

## How the plane normal was determined
1. All 12 printed Cartesian nuclei were used in the geometry frame (Å).
2. A least-squares plane was fitted to the nuclear coordinates; the smallest singular-vector direction was taken as the plane normal.
3. Resulting normal:  
   **`n = [-0.002313811, 0.010736157, 0.999939689]`**, essentially the lab **+z** direction. The sign of the normal is arbitrary.
4. Maximum nuclear deviation from the fitted plane: **2.84 × 10⁻⁶ Å**, confirming the geometry is planar to numerical precision.
5. The static tensor was projected onto `n` and onto the two in-plane axes; the in-plane 2×2 block was diagonalized to obtain the two in-plane principal values.

Note: the raw Cartesian \(\alpha_{zz}\) is **27.915719 a.u.**, close to but not identical to the projected normal component **27.910281 a.u.** The small difference (**≈0.0054 a.u.**) comes from the slight tilt of `n` and the nonzero off-diagonal tensor elements. The projected value is the appropriate out-of-plane component for the fitted molecular plane.

## Other extracted values
- Single-point energy: **−231.801919830457 Eh**
- Dipole moment magnitude: **3.016 × 10⁻⁶ Debye** (essentially zero)
- HOMO–LUMO gap: **7.13 eV**
- Dipole source: output section `DIPOLE MOMENT`; orbital source: `ORBITAL ENERGIES`.

No calculation failures were recorded. For reproduction, verify the ORCA `.inp` contains the intended **PBE0/def2-SVP static polarizability** setup and inspect the `STATIC POLARIZABILITY TENSOR` block in the `.out`.