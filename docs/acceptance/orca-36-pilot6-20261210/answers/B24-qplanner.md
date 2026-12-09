# 水二聚体解离能报告

## 结果摘要

| 项目 | 值 | 单位 |
|---|---:|---|
| 二聚体电子能 \(E_{\mathrm{dimer}}\) | **−152.84575996179** | Eh |
| 单体电子能 \(E_{\mathrm{monomer}}\) | **−76.418888085638** | Eh |
| 解离能 \(D_e = 2E_{\mathrm{monomer}} - E_{\mathrm{dimer}}\) | **+0.007983790514** | Eh |
| 同上 | **+5.0099** | kcal/mol |
| 同上 | **+20.9614** | kJ/mol |
| 同上 | **+0.21725** | eV |

按题目给定公式，解离能为正值，表示二聚体电子能比两个分离单体之和低约 **5.01 kcal/mol**。这是固定几何下的电子解离能，未包含零点能、热校正或频率校正。

## 来源与计算步骤

- 二聚体单点：`sp_dimer`，作业 `sp_48400_650966`  
  - 输入：`E:\Q-Planner\runs\20261209T181817Z-910b6111051b\jobs\sp_48400_650966\sp_48400_650966.inp`
  - 输出：`E:\Q-Planner\runs\20261209T181817Z-910b6111051b\jobs\sp_48400_650966\sp_48400_650966.out`
  - 提取能量：`sp_dimer.energy_eh = -152.84575996179 Eh`

- 单体单点：`sp_monomer`，作业 `sp_48400_650969`  
  - 输入：`E:\Q-Planner\runs\20261209T181817Z-910b6111051b\jobs\sp_48400_650969\sp_48400_650969.inp`
  - 输出：`E:\Q-Planner\runs\20261209T181817Z-910b6111051b\jobs\sp_48400_650969\sp_48400_650969.out`
  - 提取能量：`sp_monomer.energy_eh = -76.418888085638 Eh`

两者均来自本次运行中的 ORCA 单点能作业，状态为 `ok`。计划中指定为固定几何、气相单点能计算；体系设定电荷 0、自旋多重度 1。运行记录中几何元数据本身显示 `q=None, mult=None`，系统给出的回退值为 `charge=0, multiplicity=1`。

## 计算式

\[
D_e = 2(-76.418888085638) - (-152.84575996179)
    = 0.007983790514\ \mathrm{Eh}
\]

换算使用标准常数：1 Eh = 627.5094740631 kcal/mol = 2625.499639 kJ/mol = 27.211386245988 eV。

## 失败记录与后续步骤

工作流最终状态为 **error**，但两个 ORCA 单点计算本身均成功。失败发生在后处理表达式节点：

- `calc_diss_eh`：`invalid syntax (<unknown>, line 1)`  
  表达式：`2*$(artifacts.E_monomer_eh) - $(artifacts.E_dimer_eh)`
- `calc_diss_kcal`：同样因表达式语法错误失败  
  表达式：`$(artifacts.E_diss_eh) * $(settings.eh_to_kcal_mol)`

原因：`$(artifacts... )` 占位符语法未被计算节点接受。建议改为该工作流支持的 artifact 引用格式，或直接在已成功保存的 `sp_dimer.energy_eh`、`sp_monomer.energy_eh` 上重跑后处理；无需重新运行 ORCA 单点计算。

保存的运行报告：
- `runtime_reports\orchestrator_20261209T181844Z_20261209T181838Z.json`
- `runtime_reports\orchestrator_20261209T181844Z_20261209T181838Z.md`