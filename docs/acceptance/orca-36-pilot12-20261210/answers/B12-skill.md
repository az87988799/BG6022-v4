甲醇（Methanol，CH₃OH）在气相 PBE/STO-3G 优化后的 **C–O 键长为 1.471481 Å**，**最终电子能量为 −114.040416113315 Eh**。计算采用电荷 0、自旋多重度 1、单核和 `%maxcore 192`，实际启动 ORCA 1 次。

由名称确定甲醇的连接关系 `CH₃–OH`（SMILES `CO`），用 RDKit ETKDGv3 生成初始构型，再用 MMFF94 预优化。初始和最终 XYZ 采用相同的原子顺序：1 为 C，2 为 O，3–5 为甲基 H，6 为羟基 H。最终键长由 `job.xyz` 中原子 1 和 2 的坐标计算，与 ORCA 内坐标表第 2000 行的 **1.4715 Å** 一致。

ORCA 在 4 个几何优化循环后报告收敛。第 1968–1988 行显示，两个步长指标均达到阈值，两个梯度指标和能量变化仍略高于各自阈值。ORCA 根据更小的步长和接近阈值的梯度判定收敛。最终坐标上的 SCF 在第 2342 行报告收敛，第 2535 行给出最终能量，第 2718 行记录正常终止。[原始输出](/task/opt-01/job.out:1968)

**证据文件**

- 结构与映射：[初始 XYZ](/task/structure/candidate-01.xyz)、[最终 XYZ](/task/opt-01/job.xyz)、[原子映射](/task/atom_mapping.json)、[初始结构生成记录](/task/structure/preparation.json)
- 作业文件：[实际输入](/task/opt-01/job.inp)、[原始输出](/task/opt-01/job.out)、[运行记录](/task/opt-01/launch.json)、[证据索引](/task/evidence.json)
- 提交脚本在启动 ORCA 前拒绝了 `PBE` 参数，随后改用原生输入完成计算。[参数拒绝记录](/task/orca-01-launch.log)