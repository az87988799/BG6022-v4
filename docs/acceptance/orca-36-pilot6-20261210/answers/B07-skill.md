**E(水) − E(气) = −0.013283044032 Eₕ（Hartree），约为 −34.87 kJ/mol。** 在同一乙酸几何上，CPCM 水相的单点能低于气相。

两次计算均使用 ORCA 6.1.1 和 r²SCAN-3c，直接采用 `input/acetic_acid.xyz` 的 Å 坐标，电荷为 0，自旋多重度为 1。每次作业均使用单核并显式设置 `%maxcore 192`。两次 SCF 均收敛，ORCA 均正常终止。

| 条件 | `FINAL SINGLE POINT ENERGY`（Eₕ） | 原始输出 | 实际输入与运行记录 |
|---|---:|---|---|
| 气相 | −229.037535297830 | [job.out 第 914 行](/task/evidence/gas/job.out:914) | [输入](/task/evidence/gas/job.inp) · [运行记录](/task/evidence/gas/run.json) |
| CPCM 水 | −229.050818341862 | [job.out 第 949 行](/task/evidence/water/job.out:949) | [输入](/task/evidence/water/job.inp) · [运行记录](/task/evidence/water/run.json) |

auto-orca 提交脚本在启动前拒绝了 `r2SCAN-3c` 关键字。随后直接调用原生 ORCA 完成两次计算，并用技能脚本核对输出。提交失败记录见 [气相日志](/task/evidence/gas.runner.log)和[水相日志](/task/evidence/water.runner.log)。