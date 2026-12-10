---
name: orca-fast
description: 用本机 ORCA 完成条件明确的量化计算，或只读核查已有输出。适用于固定几何能差、优化结构、振动及电子性质，需要数值和可定位的原始证据时使用。
---

# ORCA Fast

先按题面选计算条件和所需证据。取得结构后，在一次 Python 工具调用内顺序完成建输入、运行和按题取证。每个作业单独存档。将完整数据留在文件中，给模型回显所求值、单位、必要检查、原文行号及交付文件路径。仅在缺项、歧义或失败时继续定点查询。

## 运行入口

`job = Path(os.environ["SKILL_DIR"]) / "scripts/orca_job.py"`。用 `subprocess.run([sys.executable, str(job), ...])` 调用。坐标用 Å，电荷、自旋和资源按题面传入。

- **气相 XYZ**　`run --xyz A.xyz --task sp --method PBE0 --basis def2-SVP --charge 0 --mult 1 --cores 1 --maxcore-mb 192 --out-dir jobs/A --brief`。任务可选 `sp/opt/freq/optfreq`。模板支持 PBE0、B3LYP、CAM-B3LYP 配 def2-SVP、SVPD、TZVP 或 TZVPD，以及自带基组的 r2SCAN-3c。SCF 默认使用方法的原设置；题目指定时才改变阈值。
- **两份同组成气相构象**　`compare --a A.xyz --b B.xyz --method … --charge … --mult … --cores … --maxcore-mb … --out-dir jobs/pair --summary`。按方法传基组。直接引用已核对的 E(B)−E(A)、两个能量及原文。不同组成或多种介质分别计算各组分，在同一段 Python 中按题设计量系数求差。
- **同位素谐频**　在 `run --xyz … --task freq` 或 `optfreq` 上为每个指定原子加 `--mass-u 原子序号 质量`，按输入 XYZ 从 1 编号、以 u 计；需要几个就重复几次。模板使用 ORCA 的 `Freq`，从本次 Hessian 核实实际质量。题目要求数值差分或所用方法确需数值 Hessian 时，才另选 `NumFreq`。
- **特殊原生输入**　`run --input …` 支持受限的闭壳层单重态 TD-DFT。溶剂、静态响应或其他模板外条件，可在已获准的计算环境内写原生 `.inp`，用 `ORCA_EXE` 在新目录直接运行，保存输入、退出码及完整输出。核对实际生效的条件。
- **已有输出**　`read --output jobs/A/job.out --task opt --brief` 只读。成功回显可直接引用。失败时查诊断和原始行；外部输出没有匹配回执时，进程退出码未知。题目要求补算时才启动作业。

## 按题取证

基本检查之外的量，在同一次 Python 调用中读取本次 `.out/.hess/.xyz`，按原生表头定位、校验并计算。按需要交付初末 XYZ、原子映射、组分或方向。通用能量或正常终止本身不足以验证其他性质。

- 结构与振动：核对优化收敛和最终坐标。极小点需完整频率。做模式归属或同位素判断时，使用 `scripts/bond_modes.py` 的 `blocks = sections(Path(hess))` 读取带行号的实际质量、坐标和频率，`mode_columns(blocks["$normal_modes"], 3*N)` 返回各模式位移列及来源行。核对 Hessian 与所求结构，用位移作归属。IR 或电子跃迁可在 `--brief` 后加 `--mode N` 或 `--root N`。
- 电子性质：取本次作业的原生性质表，保留单位、坐标系或占据数；响应性质还要核对响应收敛。派生量用表内精度计算，返回所问分量及原文位置。详细键投影或光谱解释见[化学参考](references/chemistry.md)相应小节。
