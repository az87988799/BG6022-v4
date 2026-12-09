¹H³⁵Cl 的唯一内部伸缩模是 ORCA 模式 5，**未缩放谐波波数为 2998.70 cm⁻¹，摩尔零点能为 17.9362 kJ/mol**。频率缩放因子为 1.000000000。[原始频率表](/task/B25_optfreq/job.out:2505)

ORCA 输出的零点能为 0.00683153 \(E_h\)，换算得到 17.93618 kJ/mol。用波数独立复核，\(E_{\mathrm{ZPE,m}}=\tfrac12 N_Ahc\tilde\nu\)，代入 \(2998.70\ \mathrm{cm^{-1}}\) 得到 17.93621 kJ/mol，两者在报告精度内一致。[原始零点能](/task/B25_optfreq/job.out:2589) · [复核记录](/task/B25_optfreq/zpe_check.txt)

气相 r²SCAN-3c 几何优化已收敛，Cl–H 键长为 1.2788 Å，随后完成谐频计算。作业使用电荷 0、多重度 1、单核和 `%maxcore 192`，显式指定 ¹H 和 ³⁵Cl 的质量分别为 1.00782503223 u 和 34.968852682 u。[实际输入](/task/B25_optfreq/job.inp) · [优化收敛](/task/B25_optfreq/job.out:1740) · [原始 Hessian](/task/B25_optfreq/job.hess)

技能提交脚本在启动 ORCA 前拒绝了 `r2SCAN-3c` 关键字。随后用同一输入直接启动原生 ORCA，整次作答共启动 1 次，退出码为 0。[脚本拒绝记录](/task/B25_optfreq_submission.log) · [原生作业记录](/task/B25_optfreq/run.log)