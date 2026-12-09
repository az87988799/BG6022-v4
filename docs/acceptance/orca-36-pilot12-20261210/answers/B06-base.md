**正丁烷的能差 \(E(G)-E(T)=+0.000950880819\ E_\mathrm{h}=+2.49654\ \mathrm{kJ\,mol^{-1}}\)**。旁式（G）的电子能高于反式（T）。

两次气相 r²SCAN-3c 固定几何单点计算均正常结束。作业按 T、G 顺序执行，每次使用单核并设置 `%maxcore 192`。能量取自 ORCA 6.1.1 原始输出第 1034 行的 `FINAL SINGLE POINT ENERGY`。

| 构象 | 电子能（\(E_\mathrm{h}\)） | 实际输入 | 原始输出 | 作业记录 |
|---|---:|---|---|---|
| 反式 T | −158.392169844433 | [butane_T.inp](/task/evidence/T/butane_T.inp) | [butane_T.out](/task/evidence/T/butane_T.out:1034) | [T/job.json](/task/evidence/T/job.json) |
| 旁式 G | −158.391218963614 | [butane_G.inp](/task/evidence/G/butane_G.inp) | [butane_G.out](/task/evidence/G/butane_G.out:1034) | [G/job.json](/task/evidence/G/job.json) |

差值与单位换算记录见 [evidence/result.json](/task/evidence/result.json)。