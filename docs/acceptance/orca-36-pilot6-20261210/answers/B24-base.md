水二聚体的固定几何电子解离能为 **+0.007983790509 \(E_h\)**，即 **+20.96144 kJ/mol**。

| 组分 | 电子能（\(E_h\)） | ORCA 原始出处 |
|---|---:|---|
| 水二聚体 | −152.845759961785 | [water_dimer.out](/task/evidence/01_water_dimer/water_dimer.out:844) 第 844 行 |
| 水单体 | −76.418888085638 | [water_monomer.out](/task/evidence/02_water_monomer/water_monomer.out:768) 第 768 行 |

两项电子能均取自 `FINAL SINGLE POINT ENERGY`。按 \(2E(\text{单体})-E(\text{二聚体})\) 计算。两次 ORCA 作业均正常结束，采用气相 r²SCAN-3c、给定 Å 几何、电荷 0、多重度 1，单核运行并显式设置 `%maxcore 192`，未加热校正或反校正。

- 二聚体证据：[实际输入](/task/evidence/01_water_dimer/water_dimer.inp) · [作业记录](/task/evidence/01_water_dimer/run.json)
- 单体证据：[实际输入](/task/evidence/02_water_monomer/water_monomer.inp) · [作业记录](/task/evidence/02_water_monomer/run.json)