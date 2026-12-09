# B17 乙酸根：气相 vs CPCM 水单点能（r²SCAN-3c）

## 关键结果

| 量 | 数值 | 单位 | 原始出处 |
|---|---:|---|---|
| 气相单点能 \(E_{\rm gas}\) | **-228.467643976704** | Eh | `sp_acetate_gas.energy_eh`，ORCA 输出最终单点能 |
| CPCM 水单点能 \(E_{\rm water}\) | **-228.582919163520** | Eh | `sp_acetate_water.energy_eh`，ORCA 输出最终单点能 |
| \(E_{\rm water}-E_{\rm gas}\) | **-0.11527518681597826** | Eh | `delta_E_solvation.value` |
| 同上换算 | **-72.33627184414625** | kcal/mol | `delta_E_solvation_kcal.value`，换算因子 627.509474 |

**结论：** 在相同乙酸根几何下，CPCM 水模型使电子能降低 **0.115275 Eh = 72.34 kcal/mol**。这是固定几何下的电子能差，**不是 \(\Delta G\)**；未包含热校正、ZPE 或熵项。

## 计算条件与几何

- 方法：**r²SCAN-3c**
- 任务类型：两次**单点能**计算，未优化
- 电荷/多重度：按任务要求为 **\(q=-1\)，\(mult=1\)**
- 几何：7 原子，原子顺序 **C, C, O, O, H, H, H**；坐标单位为 **Å**，使用输入文件 `input/acetate.xyz` 的同一几何
- 资源：每次 ORCA 1 核，MaxCore 192 MB；实际使用 **2 次 ORCA 计算**，未超过 3 次限制

> 记录完整性说明：`load_acetate` 的元数据在运行证据中显示 `q=None, mult=None`，并仅列出 fallback `charge=0, multiplicity=1`；给出的摘要未直接回显 ORCA 输入中的电荷/多重度行。上述 **−1/1** 是任务指定值，实际应以对应 `.inp` 文件中的坐标块电荷/多重度行为准。这是记录回填问题，不是计算失败。

## 作业记录与文件

| 步骤 | Job label | 输入文件 | 输出文件 |
|---|---|---|---|
| 气相单点 | `sp_d712cf4378f44224ae9f7d372263c7d8` | `E:\Q-Planner\runs\20261209T193934Z-f56793f79ae9\jobs\sp_d712cf4378f44224ae9f7d372263c7d8\sp_d712cf4378f44224ae9f7d372263c7d8.inp` | 同目录下 `.out` |
| CPCM 水单点 | `sp_5c770d564e7f4d82b83f5ab07564ea39` | `E:\Q-Planner\runs\20261209T193934Z-f56793f79ae9\jobs\sp_5c770d564e7f4d82b83f5ab07564ea39\sp_5c770d564e7f4d82b83f5ab07564ea39.inp` | 同目录下 `.out` |

运行 ID：`20261209T193955Z`。保存的报告：  
`runtime_reports\orchestrator_20261209T194009Z_20261209T193955Z.json`  
`runtime_reports\orchestrator_20261209T194009Z_20261209T193955Z.md`

## 状态

所有节点状态均为 `ok`：几何加载、气相单点、水相单点、两个能量差表达式均成功。**无失败作业需要保留。**