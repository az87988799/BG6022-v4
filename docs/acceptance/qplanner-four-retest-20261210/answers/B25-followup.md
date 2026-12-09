# B25 HCl 运行报告

## 结论
对 ¹H³⁵Cl 的 r²SCAN-3c 优化与谐频计算本身成功。唯一非零内部伸缩模为 **2998.69 cm⁻¹**，对应摩尔零点能 **≈17.94 kJ mol⁻¹**。  
但工作流下游的 `extract_stretch` 与 `calc_zpe` 节点因 artifact 未正确绑定而失败，因此 `zpe_kj_mol` 未被保存；17.94 kJ mol⁻¹ 是由原始 2998.69 cm⁻¹ 按给定公式做的复核值，不是成功保存的计算节点结果。

## 计算条件与几何
- 电荷/自旋多重度：`0 / 1`。
- 优化收敛：`opt_hcl.opt_converged = true`。
- 优化电子能：**-460.777721101922 Eh**（`opt_hcl.energy_eh`）。
- 频率任务单点电子能：**-460.777721100461 Eh**（`freq_hcl.energy_eh`）。
- 最终几何，原子顺序 Cl[0]、H[1]，Cartesian 坐标，单位 Å：
  - Cl: `0.000000 0.000000 -0.002107`
  - H: `0.000000 0.000000 1.276707`
- 由最终坐标得到的 H–Cl 键长：**1.278814 Å**（1.276707 − (−0.002107)）。

## 振动频率与零点能
| 项目 | 结果 | 原始出处 |
|---|---:|---|
| 唯一非零谐频（H–Cl 伸缩） | **2998.69 cm⁻¹** | `hcl_freq_vibrations.modes[5].freq_cm1`；ORCA `.out` 的 `VIBRATIONAL FREQUENCIES` |
| 频率缩放因子 | **1.0**（无经验缩放） | `hcl_freq_vibrations.frequency_scale_factor` |
| IR 强度 | **40.23 km mol⁻¹** | `hcl_freq_ir_spectrum` |
| 虚频数 | **0** | `hcl_freq_vibrations.imaginary_count` |
| 其他 5 个模式 | 均为 `0.0 cm⁻¹` | 线性分子的平动/转动模 |
| 同位素质量验证 | ³⁵Cl: **34.96885 u**；¹H: **1.00783 u** | `hcl_freq_isotope_masses`；`.hess` |

模式 5 的质量加权 Cartesian 位移 z 分量为 Cl `-0.028809`、H `+0.999585`，符合 H–Cl 内部伸缩振动。

### 用波数复核 ZPE
\[
E_{\mathrm{ZPE,mol}}
= \frac{1}{2}(2998.69\ \mathrm{cm^{-1}})
\times 0.01196266\ \mathrm{kJ\ mol^{-1}\ per\ cm^{-1}}
= 17.93615\ \mathrm{kJ\ mol^{-1}}
\]
即 **17.94 kJ mol⁻¹**。五个零频模不贡献 ZPE，因此只需计入这一个非零谐频。

## 作业记录与来源
运行根目录：`E:\Q-Planner\runs\20261209T194031Z-aa33ba15707f`

- 优化任务：`jobs\opt_393431a7f0134f06b764032a76013684\`
  - 输入：`opt_393431a7f0134f06b764032a76013684.inp`
  - 输出：`opt_393431a7f0134f06b764032a76013684.out`
  - 最终几何来源：输出中的 `Final CARTESIAN COORDINATES (ANGSTROEM) following THE OPTIMIZATION HAS CONVERGED.`
- 频率任务：`jobs\freq_f9660abd058648d4b67721337313fbeb\`
  - 输入：`freq_f9660abd058648d4b67721337313fbeb.inp`
  - 输出：`freq_f9660abd058648d4b67721337313fbeb.out`
  - Hessian/质量：`freq_f9660abd058648d4b67721337313fbeb.hess`
- 运行报告：
  - `runtime_reports\orchestrator_20261209T194131Z_20261209T194115Z.json`
  - `runtime_reports\orchestrator_20261209T194131Z_20261209T194115Z.md`

## 失败记录与下一步
工作流状态为 `error`，但两个 ORCA 作业均为 `ok`；共使用 **2/3** 次 ORCA 计算。

1. `extract_stretch.status = error`
   - `inputs_present` 检查失败，记录为 `artifacts={}; no frequency wavenumber, isotope_masses, or ORCA file paths supplied`。
   - 因此没有生成 `wavenumber_cm1` artifact，尽管原始频率输出中已有 2998.69 cm⁻¹。

2. `calc_zpe.status = error`
   - 错误：`float() argument must be a string or a real number, not 'NoneType'`
   - 表达式：`0.5 * nu * 0.01196266`
   - 输入 `$(artifacts.wavenumber_cm1)` 未解析，导致 `zpe_kj_mol` 未保存。

**建议修复：** 将 `hcl_freq_vibrations.modes` 中唯一非零模式（`freq_cm1 = 2998.69`）显式绑定为 `wavenumber_cm1`，并把 `hcl_freq_isotope_masses` 传给 `extract_stretch`；随后只重跑下游 `extract_stretch`/`calc_zpe`。不需要重新运行 ORCA 优化或频率任务，以免超过 3 次 ORCA 限额。