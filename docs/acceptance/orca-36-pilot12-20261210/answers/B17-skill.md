乙酸根在 CPCM 水中的单点电子能比气相低 **0.115275187053 \(E_h\)**。按题目指定的顺序，\(E(\text{水})-E(\text{气})=\mathbf{-0.115275187053\ E_h}\)，约为 **−302.65 kJ/mol**。

两次计算均使用 `input/acetate.xyz` 中的同一套 Å 坐标，方法为 r²SCAN-3c，电荷 **−1**，自旋多重度 **1**。ORCA 6.1.1 共启动两次，依次计算气相和 CPCM 水。每次均使用单核并显式设置 `%maxcore 192`，两次 SCF 均收敛且作业正常终止。

| 介质 | `FINAL SINGLE POINT ENERGY` (\(E_h\)) | 实际输入 | 原始输出 | 作业记录 |
|---|---:|---|---|---|
| 气相 | −228.467643976684 | [job.inp](/task/jobs/gas/job.inp) | [job.out 第 896 行](/task/jobs/gas/job.out:896) | [result.json](/task/jobs/gas/result.json) |
| CPCM 水 | −228.582919163737 | [job.inp](/task/jobs/water/job.inp) | [job.out 第 928 行](/task/jobs/water/job.out:928) | [result.json](/task/jobs/water/result.json) |

水相输出第 581 行确认溶剂为 `WATER`。[溶剂设置](/task/jobs/water/job.out:581)

auto-orca 的原生输入校验在启动前拒绝了 `r2SCAN-3c`，因此改用原生 ORCA 提交，并用技能的输出解析器核对结果。两条校验失败记录均已保留。[气相日志](/task/inputs/gas.runner.log) · [水相日志](/task/inputs/water.runner.log)