五氟苯的 **HOMO–LUMO 能隙为 6.5984 eV**。ORCA 6.1.1 在给定结构上完成了气相 PBE0/def2-SVP 闭壳层单点计算（电荷 0，多重度 1）。SCF 在 11 次迭代后收敛，作业正常结束。

| 轨道 | ORCA 原始编号（从 0 起） | 占据数 | 能量（eV） |
|---|---:|---:|---:|
| HOMO | 40 | 2.0000 | −7.8227 |
| LUMO | 41 | 0.0000 | −1.2243 |

轨道编号、占据数和能量取自原始输出 `ORBITAL ENERGIES` 表的第 751–752 行。按表中的 `E(eV)` 列相减，\(E_{\mathrm{LUMO}}-E_{\mathrm{HOMO}}=(-1.2243)-(-7.8227)=6.5984\ \mathrm{eV}\)。[原始输出 B36.out](/task/B36_orca_01/B36.out:751)

证据文件包括 [实际输入 B36.inp](/task/B36_orca_01/B36.inp)、[作业使用的 XYZ](/task/B36_orca_01/B36_pentafluorobenzene.xyz)、[作业记录 job.json](/task/B36_orca_01/job.json) 和 [带原始行号的证据摘录](/task/B36_orca_01/orbital_evidence.txt)。