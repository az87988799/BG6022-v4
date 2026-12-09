甲醇（CH₃OH）的优化后 **C–O 键长为 1.471611 Å**，最终电子能量为 **−114.039202206427 Eₕ**。使用 ORCA 6.1.1，在气相 PBE/STO-3G 水平下优化，电荷为 0，自旋多重度为 1。共启动 1 次 ORCA，使用单核并显式设置 `%maxcore 192`。

从名称得到 CH₃–OH 连接关系，以四面体碳构建初始结构，初始 C–O 键长设为 1.43 Å。初始和最终 XYZ 的原子顺序一致。按 XYZ 原子序号，1 为 C，2 为 O，3–5 为甲基 H，6 为羟基 H。ORCA 从 0 开始编号。 [初始 XYZ](/task/01_methanol_opt/initial.xyz) · [原子映射](/task/01_methanol_opt/atom_mapping.tsv)

- **键长**由 ORCA 原生最终 XYZ 中第 1、2 个原子的坐标计算。原始输出的 `B(O 1,C 0)` 条目给出 1.4716 Å。 [最终 XYZ](/task/01_methanol_opt/methanol.xyz:3) · [原始键长条目](/task/01_methanol_opt/methanol.out:2663)
- **收敛**发生在第 6 轮，能量变化、梯度和步长的五项判据均为 `YES`，ORCA 正常退出。最终能量取自收敛后的驻点能量评估。 [收敛证据](/task/01_methanol_opt/evidence.txt) · [原始能量条目](/task/01_methanol_opt/methanol.out:3175)

[ORCA 实际输入](/task/01_methanol_opt/methanol.inp) · [完整原始输出](/task/01_methanol_opt/methanol.out) · [标准错误记录](/task/01_methanol_opt/methanol.stderr) · [作业记录](/task/01_methanol_opt/job_record.json)