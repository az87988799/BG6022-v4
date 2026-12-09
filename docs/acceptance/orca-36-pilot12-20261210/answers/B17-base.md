乙酸根在 CPCM 隐式水中的单点电子能比气相低 **0.115275282081 \(E_\mathrm h\)**，即 \(E(\mathrm{水})-E(\mathrm{气})=\mathbf{-302.655}\ \mathrm{kJ\,mol^{-1}}\)。

两次计算均使用 `input/acetate.xyz` 的同一 Å 坐标，方法为 r²SCAN-3c，电荷 **−1**，自旋多重度 **1**。ORCA 6.1.1 依次完成两次单核作业，均设定 `%maxcore 192` 和 `TightSCF`，并正常终止。

| 环境 | `FINAL SINGLE POINT ENERGY`（\(E_\mathrm h\)） | 原始出处 | 实际输入 | 作业记录 |
|---|---:|---|---|---|
| 气相 | −228.467643996463 | [gas.out 第 898 行](/task/evidence/gas/gas.out:898) | [gas.inp](/task/evidence/gas/gas.inp) | [job.json](/task/evidence/gas/job.json) |
| CPCM 水 | −228.582919278544 | [water.out 第 932 行](/task/evidence/water/water.out:932) | [water.inp](/task/evidence/water/water.inp) | [job.json](/task/evidence/water/job.json) |