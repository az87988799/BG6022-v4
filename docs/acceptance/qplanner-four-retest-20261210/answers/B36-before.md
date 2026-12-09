# B36 五氟苯前线轨道能隙 — 运行报告

**Run id:** 20261209T181920Z (started 2026-12-09T18:19:20Z, finished 18:19:47Z)
**Workflow status:** ok — 2/2 节点成功（`load_pfb`, `sp_pfb`），共使用 1 次 ORCA（配额 3 次）。

## 1. 计算设置

| 项目 | 值 | 出处 |
|---|---|---|
| 方法/基组 | PBE0 / def2-SVP | 请求（plan: "Frontier orbital gap of pentafluorobenzene (PBE0/def2-SVP, gas phase)"） |
| 任务类型 | 闭壳层单点能（single point） | plan node `sp_pfb`, tool `run_sp_energy` |
| 电荷 / 多重度 | 0 / 1 | 请求；几何 `pfb` 的 q/mult 未显式设定，回退默认值 0/1 |
| 资源 | 1 核，MaxCore 192 MB | 请求 |
| 几何 | 12 原子，原样载入 `input/B36_pentafluorobenzene.xyz`（坐标单位 Å，未做优化） | `load_pfb.geometry_xyz`, `load_pfb.n_atoms = 12` |
| 输入文件 | `runs\20261209T181902Z-458e40b3dde6\jobs\sp_42848_651008\sp_42848_651008.inp` | `sp_pfb.input_file` |
| 输出文件 | `runs\20261209T181902Z-458e40b3dde6\jobs\sp_42848_651008\sp_42848_651008.out` | `sp_pfb.output_file`（作业标签 `sp_42848_651008`） |

## 2. 结果

**总能量（单点，气相）：**
E = **−727.116280922967 Eh**（`sp_pfb.energy_eh`）

**HOMO–LUMO 能隙：**
ΔE(HOMO–LUMO) = **6.5985 eV**（`sp_pfb.homo_lumo_gap_ev`）
该值为本次计算直接解析得到的数值结果。6.60 eV 的数值反映 PBE0/def2-SVP 下五氟苯（强吸电子取代）较大的 π 前沿轨道间隔，属解释性说明而非计算结果。

**偶极矩：**
|μ| = **1.445832961 Debye**（`sp_pfb.dipole_moment_debye`）
矢量分量（ORCA Cartesian X,Y,Z，打印的核坐标框架）：(+0.756643, −1.232036, −0.003322) Debye（`sp_pfb.dipole_vector_debye`；来源字段 `sp_pfb.dipole_source` = "DIPOLE MOMENT / Total Dipole Moment, Magnitude (a.u.), Magnitude (Debye)"）。
偶极几乎完全在分子平面内（z 分量 ≈ 0），与平面 C₆F₅H 对称性一致。

**Mulliken 电荷（`sp_pfb.mulliken_charges`，原子序号按输入 XYZ 顺序 0–11）：**
- C–F 碳：+0.183 ~ +0.259（C1 +0.258、C2 +0.184、C4 +0.184、C6 +0.183、C8 +0.259）
- C–H 碳：C10 = **−0.153**
- F：−0.190 ~ −0.199（F0 −0.199、F3 −0.194、F5 −0.190、F7 −0.194、F9 −0.198）
- H11：+0.060

## 3. 未取得的量：HOMO/LUMO 编号与各自能量

请求要求"根据占据数识别最高占据轨道和最低未占据轨道，报告两者编号、能量和能量差（eV）"。本次保存的证据字段中**仅包含能隙 6.5985 eV**，**未包含**：
- HOMO / LUMO 的轨道编号（如 34a / 35a 之类）
- HOMO 与 LUMO 各自的轨道本征值（Eh 或 eV）

这些量在 ORCA 输出中位于 `ORBITAL ENERGIES` 区块（列：NO / OCC / E(Eh) / E(eV)），由 OCC = 2 与 OCC = 0 的分界确定。**这些数值不能从现有证据中推断，故此处不给出，以免虚构。**

## 4. 失败/异常记录

- 无失败节点；两个节点 `status = ok`。未触发 3 次 ORCA 配额上限（实际使用 1 次），因此没有可保留的失败作业记录。
- 一处流程性不一致：几何 `pfb` 的 `q` / `mult` 字段为 `None`，实际使用的是默认回退值 0/1。结果与请求一致，但该参数未经显式校验。

## 5. 建议的下一步（补齐缺失值）

从 `sp_42848_651008.out` 中提取 `ORBITAL ENERGIES` 区块，取最后一个 OCC = 2 的行（HOMO）与第一个 OCC = 0 的行（LUMO），记录其 NO、E(Eh)、E(eV)，并用 E(LUMO) − E(HOMO) 与已报的 6.5985 eV 交叉核对；如有差异，检查是否使用了不同的能量单位换算（1 Eh = 27.211386 eV）或是否读取了不同的轨道（如 α/β 或不同不可约表示）。