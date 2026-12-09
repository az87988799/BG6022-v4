水二聚体的固定几何电子解离能为 **+0.007983790509 \(E_\mathrm{h}\)**，即 **+20.9614 kJ/mol**（**+5.0099 kcal/mol**）。正号表示解离为两个给定几何的水单体需要能量。

| 组分 | 电子能（\(E_\mathrm{h}\)） | 实际输入 | ORCA 原始输出中的 `FINAL SINGLE POINT ENERGY` | 作业记录 |
|---|---:|---|---|---|
| 水二聚体 | −152.845759961785 | [job.inp](/task/jobs/water_dimer/job.inp) | [job.out 第 843 行](/task/jobs/water_dimer/job.out:843) | [result.json](/task/jobs/water_dimer/result.json) |
| 水单体 | −76.418888085638 | [job.inp](/task/jobs/water_monomer/job.inp) | [job.out 第 767 行](/task/jobs/water_monomer/job.out:767) | [result.json](/task/jobs/water_monomer/result.json) |

\[
2E(\text{单体})-E(\text{二聚体})
=2(-76.418888085638)-(-152.845759961785)
=+0.007983790509\ E_\mathrm{h}.
\]

两项作业均使用 ORCA 6.1.1，在给定 Å 坐标上进行气相 r²SCAN-3c 单点计算。电荷为 0，自旋多重度为 1，每项作业使用单核并显式设置 `%maxcore 192`。两项 SCF 均收敛，ORCA 均正常终止。能量差未另加热校正或反校正。