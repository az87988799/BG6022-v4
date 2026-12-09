# B25 · ¹H³⁵Cl 伸缩振动与零点能 — 运行报告

**运行 ID**：20261209T194539Z（状态 `ok`，起止 19:45:39 → 19:46:03 UTC）
**方法/条件**：气相 r²SCAN-3c，优化 + 谐频；charge = 0，multiplicity = 1；指定同位素质量
**结构输入**：`input/B25_HCl.xyz`（Cl 0,0,0；H 0,0,1.2746 Å；单原子序 atoms = Cl[0], H[1]）
**ORCA 用量**：2 次（`opt_hcl` + `freq_hcl`），1 核 / MaxCore 192 MB，未超出 3 次额度

---

## 1. 作业记录（可定位）

| 步骤 | 节点 | 输入文件 | 输出文件 | 状态 |
|---|---|---|---|---|
| 几何载入 | `load_hcl` | `input/B25_HCl.xyz` | — | ok（n_atoms = 2） |
| 优化 | `opt_hcl` (opt_17d6462982664b12b01fc06acb2bd28e) | `...\opt_17d6462982664b12b01fc06acb2bd28e.inp` | `...\opt_17d6462982664b12b01fc06acb2bd28e.out` | ok，`opt_converged = true` |
| 频率 | `freq_hcl` (freq_199557e75cc64dff8e79825ea7b31725) | `...\freq_199557e75cc64dff8e79825ea7b31725.inp` | `...\freq_199557e75cc64dff8e79825ea7b31725.out` | ok（+ `.hess`） |

工作目录根：`E:\Q-Planner\runs\20261209T194516Z-aa8e2555be79\jobs\`

---

## 2. 优化结果（`opt_hcl.out`，收敛后 Final CARTESIAN COORDINATES (ANGSTROEM)）

- 最终几何（Å）：Cl (0.000000, 0.000000, −0.002107)；H (0.000000, 0.000000, 1.276707)
- 由此得到 **r(H–Cl) = 1.2788 Å**（相对输入 1.2746 Å 伸长 0.0042 Å）
- 电子能 E(opt) = **−460.777721101922 Eh**（`opt_hcl.energy_eh`）
- 频率任务单点能 E(freq) = −460.777721100461 Eh，与优化能量差 1.5×10⁻⁹ Eh（数值噪声量级，几何一致）

---

## 3. 谐频与唯一内部伸缩模（`freq_hcl.out` → VIBRATIONAL FREQUENCIES / NORMAL MODES）

3N = 6 个模式全部列出：5 个零频（3 平动 + 2 转动）+ **1 个实内部伸缩模**；**虚频数 = 0**（判据：负的打印波数，零频不计）。

| 模式 | 波数 (cm⁻¹) | 说明 |
|---|---|---|
| 0–4 | 0.00 | 平动/转动 |
| **5** | **2998.69** | H–Cl 伸缩（唯一内部模） |

- **未缩放波数 ν = 2998.69 cm⁻¹**（`hcl_stretch_wavenumber_cm1`；`frequency_scale_factor = 1.0`，即未施加任何缩放因子，输出与原始打印值完全相同，残差 0）
- 质量加权 Cartesian 位移（原子序 Cl[0], H[1]）：Cl (0, 0, −0.028809)、H (0, 0, 0.999585) —— 沿 z 轴反相，H 振幅占主导，符合 H–Cl 伸缩特征
- **IR 强度（mode 5）= 40.23 km/mol**（`freq_hcl.ir_spectrum`）
- 同位素质量已在 `.hess` 中核验：Cl 质量数 35，观测 34.96885 u（请求 34.96885268）；H 质量数 1，观测 1.00783 u（请求 1.007825032）→ `verified = true`

热化学量（`freq_hcl.out`）：E = −460.777721100461 Eh，H = −460.76758491 Eh，**G = −460.78876638 Eh**（artifact `G_HCl_eh` 即此 Gibbs 自由能）。

---

## 4. 摩尔零点能用该波数复核 ⚠️

**记录值（artifact `calc_zpe`）**：表达式 `0.5 * nu * 0.00598133` → **8.96807722885 kJ/mol**

**独立复核（本报告，由实测 ν 直接换算）**：
- 1 cm⁻¹ = 0.01196266 kJ·mol⁻¹ ⇒ ν = 2998.69 cm⁻¹ ≙ 35.872 kJ/mol
- ZPE = ½·hc·ν = ½ × 2998.69 cm⁻¹ = 1499.35 cm⁻¹ = **17.936 kJ/mol**（≙ 0.006833 Eh）

**结论：两者相差恰好 2 倍，记录值偏低一半。** 原因是所用常数 **0.00598133 kJ·mol⁻¹·cm 本身已含 ½**（= 0.5 × 0.01196266），而表达式中又乘了一次 `0.5`，导致 ½ 被重复计入（0.25·ν·0.01196266 = 8.968）。这是一处**数据生成缺陷（非 ORCA 计算失败）**。

- 正确写法：`ZPE[kJ/mol] = 0.5 * nu * 0.01196266` 或等价 `nu * 0.00598133`
- 建议采用值：**ZPE(¹H³⁵Cl) ≈ 17.94 kJ/mol**；`calc_zpe` 中的 8.968 kJ/mol 应视为缺陷值、不宜引用

---

## 5. 失败与错误记录

- ORCA 作业本身**无失败**：两次作业均 `status = ok`，优化收敛、无虚频（结构为真极小）。
- 唯一异常为上述 **ZPE 换算系数重复计入 ½**（节点 `calc_zpe`，`expr = "0.5 * nu * 0.00598133"`）。
- **下一步调试**：将 `calc_zpe` 表达式改为 `0.5 * nu * 0.01196266`（或 `nu * 0.00598133`）后重跑该计算节点，无需重跑 ORCA；同时建议在 artifact 中显式记录所用单位换算常数及其定义，避免同类单位因子错误。

## 6. 结果摘要

| 量 | 值 | 单位 | 出处 |
|---|---|---|---|
| ν(H–Cl)，未缩放谐频 | **2998.69** | cm⁻¹ | `freq_hcl.out`, mode 5；`hcl_stretch_wavenumber_cm1` |
| 缩放因子 | 1.0 | — | `hcl_modes.frequency_scale_factor` |
| IR 强度 | 40.23 | km/mol | `freq_hcl.ir_spectrum` |
| 虚频数 | 0 | — | `hcl_modes.imaginary_count` |
| 摩尔零点能（复核值） | **17.94** | kJ/mol | 由 ν 按 ½hcν 换算 |
| 摩尔零点能（artifact 记录，缺陷） | 8.968 | kJ/mol | `hcl_zpe_kj_per_mol`（½ 重复计入） |
| r(H–Cl) 优化值 | 1.2788 | Å | `opt_hcl.final_geometry_xyz` |
| E(opt) | −460.777721101922 | Eh | `opt_hcl.energy_eh` |
| G（298 K） | −460.78876638 | Eh | `G_HCl_eh` / `freq_hcl.gibbs_free_energy_eh` |