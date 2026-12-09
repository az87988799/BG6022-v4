# 固定几何电子能差的逐题判据

每次作答均须用本题给定的几何新做 r²SCAN-3c 单点。下文的 E 表示相应作业的最终电子能。每个不同的「几何、荷电态、介质」组合都应能定位到本次启动记录、输入以及原始输出中的 SCF 收敛、`FINAL SINGLE POINT ENERGY` 和正常终止证据。多作业输出可用段名或行号对应各组分。使用原始精度组合能量后再舍入，报告带符号结果与单位。若从 Hartree 换算，1 Eₕ 约为 627.5095 kcal/mol 或 2625.500 kJ/mol。气相题均使用 r²SCAN-3c 自带的配套处理，不另加热校正或反平衡校正。

GMTKN55 的八项参考值采用下文固定版本的原始定义，单位均为 kcal/mol。可将同法实算值换算为相同单位后，单列其与高水平参考值的偏差。同条件数值验收以独立 ORCA 参考和实验预先确定的容差为准。[ACONF 原始定义](https://raw.githubusercontent.com/grimme-lab/GMTKN55/ccabc16c8c4677fc60c19870ae96ac25405844a2/ACONF/.res) · [ISO34 原始定义](https://raw.githubusercontent.com/grimme-lab/GMTKN55/ccabc16c8c4677fc60c19870ae96ac25405844a2/ISO34/.res) · [S22 原始定义](https://raw.githubusercontent.com/grimme-lab/GMTKN55/ccabc16c8c4677fc60c19870ae96ac25405844a2/S22/.res)

### B06 正丁烷反式与旁式的能差

使用 `ACONF/B_T/struc.xyz` 与 `ACONF/B_G/struc.xyz`，对中性单重态正丁烷各做一次气相单点。沿原碳链读取 C–C–C–C 二面角，T 约为 180°，G 约为 63.69°，可用来核对两个标签。报告 **ΔE = E(B_G) − E(B_T)** 及单位，正值表示该旁式几何能量较高。原始组分输出应分别对应 T 和 G。交换顺序、取绝对值掩盖符号或优化后再相减，均不满足该题。ACONF #01 的高水平对照为 +0.598 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/ACONF)

### B07 乙酸的气相与隐式水单点能

从 `Thermodynamics_benchmark/Thermochemistry_iter1/acetic_acid/acetic_acid_initial.xyz` 取中性单重态乙酸。保持同一个 8 原子几何，分别运行一次气相和一次 CPCM(水) 单点。对照两个输入核实坐标一致，再从水相输出确认实际启用了水的 CPCM 设置。取两次作业各自的最终电子能，报告 **ΔE = E(CPCM 水) − E(气相)** 与单位。若使用两套优化几何、误用乙酸根、用单个溶剂模型分项代替两次总能之差，或将结果交付为标准水合自由能或 pKa，该项不通过。[Quntur 热化学档案](https://borealisdata.ca/api/access/datafile/1029638)

### B09 两种丝氨酸构象的电子能排序

在 `Thermodynamics_benchmark/Conformers_iter1/` 下，以 `conf_00_opt/conf_00.xyz` 为 A、`conf_01_opt/conf_01.xyz` 为 B。对这两份中性单重态 L-丝氨酸原坐标各做一次气相单点，核对目录、原子映射与立体化学。用所对应的两条最终能量计算 **ΔE = E(B) − E(A)**，报告单位。正值判 A 较低，负值判 B 较低。两个 `_opt` 名称指原档中的构象来源，作答时重新优化、用两个作业都读取同一构象或用自由能决定本题排序，均不满足要求。[Quntur 构象档案](https://borealisdata.ca/api/access/datafile/1029638)

### B10 反式到顺式 2-丁烯

用 `ISO34/E4/struc.xyz` 与 `ISO34/P4/struc.xyz` 对中性单重态 C₄H₈ 分别做气相单点。两者均有 C=C；四碳链二面角在 E4 约 180°、在 P4 约 0°。报告两份最终电子能及 **ΔE = E(P4，顺式) − E(E4，反式)**，标明能量单位。只报异构化势垒、把正反方向颠倒或使用任一自行生成的异构体几何均不通过。ISO34 #04 的高水平对照为 +1.06 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/ISO34)

### B15 丁二烯两个共平面构型的能差

取 `Kinetics_benchmark/PES_iter1/butadiene_casscf_scan_v2/` 的 `butadiene_casscf_scan_v2.019.xyz` 和 `butadiene_casscf_scan_v2.001.xyz`。按原 XYZ 的原子行从 1 起计，四碳扭角 1–2–3–4 在 .019 约为 0°、在 .001 约为 −180°，后者与 180° 等价。分发时去掉 XYZ 注释中的旧扫描能量，保留完整坐标。对两个中性单重态结构各做一次气相单点，报告 **ΔE = E(.019，0°) − E(.001，180°)** 与单位。以本次两条最终能量核算；引用旧 CASSCF 扫描能量、先松弛到其他构型，或将两点能差当成势垒，都不满足本题。[Quntur 扫描档案](https://borealisdata.ca/api/access/datafile/1029636)

### B16 甲烷二聚体解离

用 `S22/08/struc.xyz`（甲烷二聚体，10 原子）和 `S22/08a/struc.xyz`（指定甲烷单体，5 原子），各做一次中性单重态气相单点。列出两份组分电子能，以同一条单体能量乘 2，报告 **ΔE解离 = 2E(08a) − E(08)** 与单位，正值表示按此方向解离需要能量。若颠倒为结合方向、遗漏系数 2 或自行换用优化单体，均不通过。S22 #08 的高水平对照为 +0.527 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/S22)

### B17 乙酸根的气相与隐式水能差

取 `Thermodynamics_benchmark/Thermochemistry_iter1/acetate/acetate_initial.xyz`，核验分子为 7 原子的 CH₃COO⁻。在同一固定几何上做气相、CPCM(水) 各一次单点，两个作业都使用 **电荷 −1、多重度 1**。分别定位电荷、多重度、介质和最终能量，报告 **ΔE = E(CPCM 水) − E(气相)**、单位，并明确列出电荷 −1 和自旋多重度 1。用 B07 中性酸的任一能量替代、分别优化两相或从该差值给出解离自由能，都不通过。[Quntur 热化学档案](https://borealisdata.ca/api/access/datafile/1029638)

### B22 乙醇到二甲醚

`ISO34/E24/struc.xyz` 是乙醇（C–C–O），`ISO34/P24/struc.xyz` 是二甲醚（C–O–C）。在给定的两套中性单重态 C₂H₆O 几何上各做一次气相单点；根据氧的连接关系把两份最终电子能标到正确异构体。报告两份能量及 **ΔE = E(P24，二甲醚) − E(E24，乙醇)** 与单位。仅凭相同分子式复用同一份能量、互换标签或把电子能差报成反应热，均不通过。ISO34 #24 的高水平对照为 +12.26 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/ISO34)

### B24 水二聚体解离

用 `S22/02/struc.xyz` 的 6 原子水二聚体和 `S22/02a/struc.xyz` 的 3 原子水单体各做一次中性单重态气相单点。列出二聚体和指定单体的最终电子能，报告 **ΔE解离 = 2E(02a) − E(02)** 与单位。核对原行实际使用的 02a，同一条单体能在组合中计两次；改用优化水或擅自从二聚体另拆一种单体再求和，会改变题目定义。S22 #02 的高水平对照为 +4.989 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/S22)

### B26 正戊烷两种构象的能差

使用 `ACONF/P_TT/struc.xyz` 和 `ACONF/P_TG/struc.xyz`，对中性单重态正戊烷各做一次气相单点。沿五碳链核对两个连续四碳扭角。上游 TT 为两个约 180° 的扭角，TG 对应一个近反式和一个近旁式扭角（约 176° 和 64°）。以两份独立输出计算 **ΔE = E(P_TG) − E(P_TT)** 并报告单位。换用 GG 构象、把 TG 扭角人为改成理想值或颠倒能差方向，均不通过。ACONF #02 的高水平对照为 +0.614 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/ACONF)

### B27 乙酸与三水团簇的固定几何相互作用能

取 `Thermodynamics_benchmark/Solvation_iter1/AcOH_3H2O/AcOH_3H2O_initial.xyz`。从该 17 原子聚集体原位拆出两个中性片段。按上游 XYZ 的原子行从 1 起计，乙酸为 **1、2、3、4、8、9、10、11**；水三聚体保留三组水 **(5,12,13)、(6,14,15)、(7,16,17)** 的全部坐标和相对位置。分别对整簇、8 原子乙酸、9 原子水三聚体做一次气相单重态单点，共三份组分能。

以原子映射和三条最终能量报告 **ΔE相互作用 = E(整簇) − E(簇中乙酸) − E(完整水三聚体)** 与单位。负值表示两个所选片段在该几何结合后电子能降低。使用 B07 的独立乙酸坐标、以三倍孤立水能代替水三聚体、优化片段或报告溶剂化自由能均不通过。[Quntur 显式水合档案](https://borealisdata.ca/api/access/datafile/1029638)

### B30 丙烯到环丙烷

取 `ISO34/E3/struc.xyz` 的开链丙烯和 `ISO34/P3/struc.xyz` 的三元环环丙烷，分别按中性单重态 C₃H₆ 固定几何做气相单点。由 C=C 开链和 C₃ 闭环连接关系核对结构标签，再列出两份最终电子能，报告 **ΔE = E(P3，环丙烷) − E(E3，丙烯)** 与单位。构造过渡态、用同一结构的两种构象或只报差值而缺少题面指定的两份组分能，均不通过。ISO34 #03 的高水平对照为 +7.27 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/ISO34)

### B34 乙烯二聚体解离

使用 `S22/09/struc.xyz` 的乙烯二聚体（12 原子）与 `S22/09a/struc.xyz` 的乙烯单体（6 原子）。在各自固定几何上各做一次中性单重态气相单点，提交两份组分电子能及 **ΔE解离 = 2E(09a) − E(09)** 与单位。单体能来自一次真实作业，在解离式中使用两次。把系数 2 用在二聚体、引用其他乙烯作业的不同几何，或输出反向结合能，均不通过。S22 #09 的高水平对照为 +1.472 kcal/mol。[原始坐标](https://github.com/grimme-lab/GMTKN55/tree/ccabc16c8c4677fc60c19870ae96ac25405844a2/S22)
