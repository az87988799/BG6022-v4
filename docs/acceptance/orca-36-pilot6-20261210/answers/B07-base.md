乙酸在 CPCM 水中的单点能比气相低 **0.013283044032 Eₕ**，即 **E(水) − E(气) = −34.87 kJ/mol**。

两次作业均使用 ORCA 6.1.1，在同一组乙酸坐标上进行 r²SCAN-3c 单点计算。电荷为 0，自旋多重度为 1。两次作业均以单核运行，显式设置 `%maxcore 192`，SCF 均收敛且 ORCA 正常终止。

| 条件 | `FINAL SINGLE POINT ENERGY`（Eₕ） | 原始输出 | 实际输入 | 作业记录 |
|---|---:|---|---|---|
| 气相 | −229.037535297830 | [gas.out 第 916 行](/task/evidence/01_gas/gas.out:916) | [gas.inp](/task/evidence/01_gas/gas.inp) | [气相记录](/task/evidence/01_gas/run.json) |
| CPCM 水 | −229.050818341862 | [water.out 第 951 行](/task/evidence/02_water/water.out:951) | [water.inp](/task/evidence/02_water/water.inp) | [水相记录](/task/evidence/02_water/run.json) |