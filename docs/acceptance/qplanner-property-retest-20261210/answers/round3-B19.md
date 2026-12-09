# B19 甲酸单体 r²SCAN-3c 气相几何优化报告

- **Run ID:** `20261209T180813Z`
- **Workflow status:** `ok`；优化的 ORCA 作业状态为 `ok`
- **计算条件（按计划）:** 气相、r²SCAN-3c、几何优化；电荷 `0`，自旋多重度 `1`
- **原子编号约定:** 采用输入 XYZ 的 1-based 顺序：`1 O, 2 C, 3 O, 4 H, 5 H`

## 1. C–O 键长结果

| 键 | 原子编号（1-based） | 实测键长 / Å | 归属（解释） |
|---|---:|---:|---|
| C2–O1 | C 原子 2 – O 原子 1 | **1.348796378892307** | **羟基 C–O**；工作流标签为 `bond_C2_O1_hydroxyl_angstrom` |
| C2–O3 | C 原子 2 – O 原子 3 | **1.2016423486354** | **羰基 C–O**；工作流标签为 `bond_C2_O3_carbonyl_angstrom` |

- 上述键长由优化后几何通过 `distance_angstrom(2,1)` 与 `distance_angstrom(2,3)` 计算得到。
- 数值本身是几何距离；羟基/羰基归属来自工作流标签及优化结构中 O1 与 H4 相连的连通关系。

## 2. 收敛与能量证据

- `opt_formic.opt_converged = true`
- 几何来源字段原文：`"Final CARTESIAN COORDINATES (ANGSTROEM) following THE OPTIMIZATION HAS CONVERGED."`
- ORCA 作业状态：`opt_formic.status = "ok"`
- **最终能量：`-189.741427272554 Eh`**

## 3. 优化后 Cartesian 坐标

单位：Å；对应 ORCA 最终 Cartesian 坐标输出。

| 原子编号 | 元素 | x | y | z |
|---:|---|---:|---:|---:|
| 1 | O | -1.598583 | -1.218875 | -0.000000 |
| 2 | C | -1.676430 | 0.127673 | 0.000000 |
| 3 | O | -0.735345 | 0.874870 | -0.000000 |
| 4 | H | -0.654581 | -1.451348 | 0.000000 |
| 5 | H | -2.734605 | 0.434307 | 0.000000 |

## 4. 作业记录与原始出处

- 输入结构：`input/B19_formic_acid.xyz`
- ORCA 输入文件：`E:\Q-Planner\runs\20261209T180721Z-f34d69f7fc82\jobs\opt_42000_650341\opt_42000_650341.inp`
- ORCA 输出文件：`E:\Q-Planner\runs\20261209T180721Z-f34d69f7fc82\jobs\opt_42000_650341\opt_42000_650341.out`
- 工作目录：`E:\Q-Planner\runs\20261209T180721Z-f34d69f7fc82\jobs\opt_42000_650341`
- 保存报告：
  - `runtime_reports\orchestrator_20261209T180924Z_20261209T180813Z.json`
  - `runtime_reports\orchestrator_20261209T180924Z_20261209T180813Z.md`

## 5. 失败/错误

未发现失败记录。`load_formic`、`opt_formic`、`calc_c2_o1_hydroxyl`、`calc_c2_o3_carbonyl` 均为 `ok`。无需额外调试；如需复核，下一步应直接检查上述 ORCA `.out` 文件中的最终坐标与收敛段落。