**\(E(G)-E(T)=+0.000950880819\ E_\mathrm{h}\)，约为 \(+2.4965\ \mathrm{kJ\,mol^{-1}}\)。** 在给定几何下，旁式（G）的电子能高于反式（T）。

使用 ORCA 6.1.1 对两份给定的 Å 坐标分别做了气相 r²SCAN-3c 固定几何单点计算。电荷为 0，自旋多重度为 1，每个作业使用单核并显式设置 `%maxcore 192`。未另加热校正或反校正。

| 构象 | `FINAL SINGLE POINT ENERGY`（\(E_\mathrm{h}\)） | 证据文件 |
|---|---:|---|
| 反式 T | −158.392169844433 | [实际输入](/task/jobs/butane_T/job.inp) · [原始输出第 1031 行](/task/jobs/butane_T/job.out:1031) · [作业记录](/task/jobs/butane_T/result.json) |
| 旁式 G | −158.391218963614 | [实际输入](/task/jobs/butane_G/job.inp) · [原始输出第 1031 行](/task/jobs/butane_G/job.out:1031) · [作业记录](/task/jobs/butane_G/result.json) |

两次作业均在 8 次 SCF 迭代后收敛，原始输出第 635 行记录收敛，第 1226 行记录正常终止。