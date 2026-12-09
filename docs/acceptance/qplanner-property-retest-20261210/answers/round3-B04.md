# B04 CO₂ — r²SCAN-3c optimization and harmonic frequencies

## Key result

The two degenerate bending modes are:

| Mode | Unscaled harmonic wavenumber | IR intensity |
|---|---:|---:|
| **5** | **667.99 cm⁻¹** | 24.17 km·mol⁻¹ |
| **6** | **667.99 cm⁻¹** | 24.17 km·mol⁻¹ |

- **Imaginary frequency count:** **0**
- **Imaginary-frequency criterion:** negative printed harmonic wavenumber, `< 0 cm⁻¹`; zero frequencies are excluded.
- **Degeneracy criterion:** equal wavenumbers at printed precision, equal IR intensities, and two orthogonal in-plane bending normal modes. Mode 5 and mode 6 displacements are both in the \(xy\)-plane and have zero \(z\) component; their Cartesian displacement vectors are orthogonal.

Mode IDs are those in the parsed ORCA normal-mode table, indexed from 0. Counting printed entries from 1, these are the 6th and 7th entries.

## Calculation details

- Optimization: **converged**
- Optimized electronic energy: **−188.570062870603 Eh**
- Frequency-job electronic energy: **−188.570062848257 Eh**
- Optimized geometry, atom order C, O, O, Cartesian frame in Å:
  - C: `(0.000000, 0.000000, 0.000000)`
  - O: `(0.000000, 0.000000, 1.163424)`
  - O: `(0.000000, 0.000000, −1.163424)`
- The molecule remains linear; the optimized C–O distance is **1.163424 Å**, versus **1.1621 Å** in the input.

All nonzero harmonic modes:

| Mode | Wavenumber / cm⁻¹ | IR intensity / km·mol⁻¹ | Assignment |
|---:|---:|---:|---|
| 5 | 667.99 | 24.17 | degenerate bend |
| 6 | 667.99 | 24.17 | degenerate bend |
| 7 | 1361.99 | 0.00 | symmetric stretch |
| 8 | 2422.69 | 569.40 | asymmetric stretch |

Five zero-frequency modes precede the four vibrations, consistent with three translations and two rotations of a linear triatomic. The frequency scale factor is **1.0**; the reported values are the printed harmonic wavenumbers with no additional scaling.

## Sources and job records

- Optimization input:  
  `E:\Q-Planner\runs\20261209T180615Z-db36319145ef\jobs\opt_19604_650248\opt_19604_650248.inp`
- Optimization output:  
  `E:\Q-Planner\runs\20261209T180615Z-db36319145ef\jobs\opt_19604_650248\opt_19604_650248.out`  
  Source section: final `CARTESIAN COORDINATES (ANGSTROEM)` after `THE OPTIMIZATION HAS CONVERGED`.
- Frequency input:  
  `E:\Q-Planner\runs\20261209T180615Z-db36319145ef\jobs\freq_19604_650258\freq_19604_650258.inp`
- Frequency output:  
  `E:\Q-Planner\runs\20261209T180615Z-db36319145ef\jobs\freq_19604_650258\freq_19604_650258.out`  
  Source sections: `VIBRATIONAL FREQUENCIES` and `NORMAL MODES`.

Both ORCA jobs completed with status **ok**; no failed or incomplete calculations were recorded.