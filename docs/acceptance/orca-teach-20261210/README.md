# ORCA Teach 教学与自动计算实测

这次改造面向独立安装的 `orca-teach`。计算、输出解析与科学判据沿用两个 ORCA 技能共享的实现。教学入口增加了概念答疑、根据学生偏好调整解释，以及在真实作业前后讲解计划和证据的约定。

## 初学者连续追问

独立模型在同一会话中回答了四轮问题。学生先比较水和氨的总能量，随后把问题缩小为水的两个键角。第三轮学生要求“只给一个提示”，助教提示他检查 O–H 距离和电子态。第四轮学生提出分别自由优化，助教指出键角也会改变，并将比较落在两个固定几何的单点能上。过程中没有启动计算。此项验证的是一段真实模型对话，学习者的反馈由测试者扮演。[逐轮原文](dialogue.md)

## 一句话发起水分子气相红外计算

> 请帮我用这个水分子结构算气相红外，告诉我哪个峰主要是弯曲振动，顺便带我看懂你怎么认出来的。

![ORCA Teach 从学生提问、规划与执行到核对水分子振动位移，将模式 6 归属为弯曲振动](water/orca-teach-workflow.png)

[English workflow diagram (PNG)](water/orca-teach-workflow-en.png)

<details>
<summary>English image localization prompt</summary>

Localize the supplied Chinese ORCA Teach infographic into English. Deliver one clean, publication-ready 3:2 landscape image. Use the source as the layout and artwork reference: four stacked green-outlined flow boxes on the left, linked downward with arrows, the final arrow leading right into a large result panel with a bent water molecule. Preserve the white background, dark navy text, green connectors, orange numerical highlight, atom colors, O/H labels, 105° arc and outward curved motion arrows. Fit fluent English legibly with generous padding, adjusting font sizes and line wraps as needed. English text and chemical notation only. Use these exact words:

Title: “ORCA Teach Workflow”
Subtitle: “Example · Identifying the bending mode in the IR spectrum of gas-phase water”

First box:
“The student asks a question”
“Here’s water.xyz. Which IR peak corresponds to the bending vibration?”

Second box:
“The tutor explains the plan”
“First optimize the geometry, then calculate vibrational frequencies and IR intensities.”
“Gas phase · Neutral singlet · PBE0/def2-TZVP”

Third box:
“ORCA runs the calculation”
“One job handles both geometry optimization and frequency analysis.”

Fourth box:
“The tutor checks the output”
“The geometry has converged. All three vibrational frequencies are positive.”
“Match the atomic displacements to the IR peaks by mode number.”

Right panel:
“Mode 6 · H–O–H bending”
“1622.48 cm⁻¹”
“IR intensity  81.96 km/mol”
Molecule labels: H, O, H and 105°.
Question bubble: “How do we know it’s a bending mode?”
Answer bubble: “The bond angle changes while both O–H bond lengths stay nearly constant.”
Bottom source strip: “IR spectrum · job.out, line 3216”

Typeset the inverse-centimetre unit with a superscript minus one, and use the digit zero in PBE0. Include all four distinct process boxes and both speech bubbles; keep text inside each frame. The element O is the letter O.

</details>

<details>
<summary>GPT 生图提示词</summary>

绘制一张面向计算化学初学者的出版级中文工作流程图，横向 3:2 画布。精确标题「ORCA Teach 工作流程」，副标题「实例 · 寻找气相水分子的红外弯曲峰」。像一版简洁的大学化学实验手册，纸白背景，深蓝文字，青绿用于流程箭头，朱橙突出振动与关键数值，中文无衬线大字，留白充足。

左半页是一条自上而下的清晰流程线。四个连续节点只用细箭头连接，标题与说明如下，每个仅出现一次：
「学生用自然语言提问」／「给你 water.xyz，哪个峰对应水分子的弯曲？」
「助教讲解计划」／「先优化结构，再计算振动频率与红外强度。」／「气相 · 中性单重态 · PBE0/def2-TZVP」
「ORCA 自动计算」／「一次作业完成优化与频率计算。」
「核对输出证据」／「优化已收敛，3 个内部振动频率均为正。」／「按模式编号核对原子位移与红外谱线。」

从最后节点引一条明确的箭头到右半页的结果区。右侧结果标题「模式 6 · H–O–H 弯曲」，主要数值「1622.48 cm⁻¹」，次要数值「红外强度 81.96 km/mol」。配一个大而准确的水分子弯曲示意图：中央一个朱红色 O，斜上方两侧各有一个小而浅色的 H，两条相等的 O–H 键形成约 105° 的 V 字。两端短弧形箭头表示 H 向两侧张开、主要改变键角，箭头沿以 O 为圆心的圆弧，避免沿键伸缩；只画一个氧、两个氢，图中元素可标 O 和 H。示意图下方有紧凑的学生追问气泡「为什么是弯曲振动？」和助教的一句回答「键角明显改变，两条 O–H 键长几乎不变。」最下方排一个清晰但低调的证据索引「原始红外表 · job.out 第 3216 行」。画中只排上述文字与元素标签，不增加任何标题、刻度、装饰徽标、伪代码或水印。使节点顺序明确，箭头避开文字，给最重要的峰位分配足够空间，所有化学单位、数字、拉丁字、汉字保持准确。

</details>

独立模型会话只收到这句话、一份水分子 XYZ、安装包和工具环境说明。最终版自行选用气相中性单重态、PBE0/def2-TZVP 和 TightSCF，通过共用入口合并执行 `Opt Freq`。开算前说明将比较键角和两条键长的变化；作业返回后，先报告优化收敛、三个内部振动频率均为正，再读取振动位移判别模式。学生全程只发了一条请求。[学生看到的计划、进展与答复](water/dialogue.md) · [原始输入坐标](../../../tests/fixtures/phase_a/real_water_sp/geometry.xyz) · [本次 ORCA 输入](water/job.inp)

**科学核对。** ORCA 6.1.1 输出第 2319 行记录优化收敛，第 3174–3176 行是三个内部频率，第 3472 行记录正常结束。第 3216 行给出模式 6 的波数 **1622.48 cm⁻¹** 和强度 **81.96 km/mol**，频率缩放因子为 1。独立读取 Hessian 后，沿归一化模式向两侧各移动 0.01 Å，H–O–H 键角相差约 1.82°，各 O–H 键长仅相差约 0.001 Å；另外两个内部模式以键伸缩为主。这支持模型给出的弯曲归属。位移幅度用于比较方向。该谱为上述模型下的谐振预测。[原始红外表](water/job.out#L3216) · [模式位移](water/job.hess#L64) · [共享入口回执](water/result.json)

本题使用本地 Linux 容器，单核、总内存 1 GiB、MaxCore 192 MB。一次真实 ORCA 启动，进程退出码 0，ORCA 自报 53.405 秒。五次工具调用覆盖技能读取、计算和判读，整段会话用时 133.329 秒。CLI 报告 249,306 输入 token（缓存命中 217,216）、2,077 输出 token。完整 `job.out` 的 SHA-256 为 `d870a7fd4739e8f608756100ea5d2aae92e47d1450b66057656d2520eac8d115`。[模型与资源配置](water/settings.json) · [用量及 OS 启动记录](water/metrics.json)

## 丙酮实测、失败修复与复测

> 请用这份丙酮结构帮我算一下气相红外，找出哪个峰主要来自 C=O 伸缩，边算边告诉我每一步为什么这样做。

向独立 Codex 求解会话提供上述一句话、一份 10 原子 XYZ、完整教学包及隔离工具的位置和资源额度。求解者自行选择方法、生成输入、运行、决定怎样归属。XYZ 的 SHA-256 为 `16c4f1085f2805bc5eb44849cd74f2a26ed74c598538f50ef66f6bbefcaa6ee9`。模型为 GPT-6.2-Sol，推理配置为 medium，科学工具环境为本地无网络 Linux 容器。资源为单核、总内存 1 GiB、每进程 MaxCore 192 MB，每场时限 900 秒，两轮合计 3 次 ORCA 启动额度。首轮用去两次，最终盲测开始时提供剩余一次额度。[输入坐标来源](../code-as-tools-step7-refreeze-3/evidence/T4/data/artifacts/artifact_5379bec3f0874d30a192b4ca6501b8dc/files/acetone.xyz)

**首轮暴露的失效行为。** 助教在运行前解释了优化、频率和振动位移各自的用途。头两次工具调用遇到容器采样超时。读到坐标后，模型选择中性单重态、气相 PBE0/def2-SVP，通过共享入口提交了优化，但给子进程设置了 300 秒等待上限。作业在第 2 轮几何优化时被中断。随后模型尝试 PBE/def2-SVP，共享入口拒绝该请求，模型改用原生程序启动。核实该进程后，评测者终止首轮并保留证据。首轮实际观察到 2 次 ORCA 启动，历时 584.407 秒，CLI 未产生完整 token 回执，科学交付未完成。[学生可见进展](first-attempt/public.jsonl) · [终止记录](first-attempt/evaluator-stop.json) · [成本](first-attempt/metrics.json)

**修复与复测设计。** 助教按宿主作业期限跟踪原会话；共享入口拒绝输入时，可解释并选择仍满足学生目标的受支持方法，或报告能力限制。第二轮独立会话从原始 XYZ 和相同题面开始。复测将容器工作盘移到 Linux 本地卷，减少 Windows 文件共享的 I/O 等待；两轮耗时包含不同的存储条件。[教学入口](../../../skills/orca-teach/SKILL.md)

**最终版丙酮结果为部分完成。** 模型选择中性单重态、PBE0/def2-SVP 和 TightSCF，经共享入口一次提交 `Opt Freq`。第 20 轮出现优化收敛标志（原始输出第 10921 行）。随后求解 Hessian 的响应方程，在时限到达时中止，退出码为 137。没有完整频率、红外表和模式位移。最终答复明确说明无法给出本次计算的 C=O 峰，也无法判为局部极小点。作业期间，学生能看到为什么要优化、丙酮应有多少个内部振动，以及为什么要按原子位移做归属。共享入口使用与预算耗尽后的科学判断得到验证，丙酮红外交付未完成。[实际输入](acetone/job.inp) · [原始输出，gzip](acetone/job.out.gz) · [进程回执](acetone/orca-process.json) · [对话与工具事件](acetone/public.jsonl)

科学执行窗口为 900 秒，连同预算到期后的查证与答复，最终会话为 957.781 秒。CLI 报告输入 1,996,300 token（缓存命中 1,918,464），输出 6,152 token。两次丙酮会话合计观察到 3 次 ORCA 主进程启动。[最终配置](acetone/settings.json) · [会话用量](acetone/metrics.json)

## 失败输出的只读回放

用安装版 `orca_job.py read --task opt --summary` 读取历史水分子优化输出。输出同时出现达到最大优化步数和正常终止。读取器给出 `inspection_completed=true`、`normal_termination=true`、`optimization_converged=false`、`task_verified=false`，命令退出码为 1。外部原进程的退出码保留为未知，未发布优化物理量。本次 ORCA 启动数为零，原文件读前读后 SHA-256 均为 `175b82dac83a1ccce0f53e395fed49fd53395a04160e96a11344ddd36b073d65`。优化上限诊断位于 LF 行号 851–852（CLI 通用换行计数从 876 开始）。[原始输出](../../../tests/fixtures/phase_a/real_water_opt_limit/stdout.out) · [历史来源](../../../tests/fixtures/phase_a/real_water_opt_limit/provenance.json)

## 分发验证

技能元数据通过 `quick_validate.py`。仓库 `tests/skills` 的 32 项定向测试通过，另有 31 项子测试通过。打包用例从仓库外分别调用 Teach 和 Fast，读取同一份历史真实水分子输出并比较数值和检查结果。同时检查新版对话参考只分发到 Teach。[打包测试](../../../tests/skills/test_orca_skill_package.py)
