---
name: orca-fast
description: 在 Windows 上用本机 ORCA 快速完成条件明确的量化计算，或只读核查已有输出。适用于固定几何能差、优化收敛、极小点、频率与单重态激发谱等需要数值及原始证据的请求。
---

# ORCA Fast

先确定所求物理量。“哪个更稳定”若可能指电子能排序或指定温度下的平衡比例，一次问清目标和影响它的条件。已有明确的方法、介质或自旋时，变更前请用户决定。

入口是安装目录下的 `scripts/orca_job.py`。宿主提供 `SKILL_DIR` 时直接使用。示例里的文件、计算条件和资源按题目替换。

**两份 XYZ 都要新算气相固定几何能差时，直接用 `compare`。** `--a` 是被减去的参照，`--b` 是待比较结构，返回 `E(B) − E(A)`。入口顺序提交两个单点，核对各自实际计算的几何、条件、SCF 和正常终止，按原始精度求差。在 Python 工具宿主中可执行下面这一次调用。

```python
import os, subprocess, sys
from pathlib import Path

job = Path(os.environ["SKILL_DIR"]) / "scripts" / "orca_job.py"
subprocess.run([sys.executable, str(job), "compare", "--a", "A.xyz", "--b", "B.xyz",
                "--method", "PBE0", "--basis", "def2-SVP", "--charge", "0", "--mult", "1",
                "--cores", "1", "--maxcore-mb", "192", "--out-dir", "jobs/comparison"])
```

PowerShell 用 `py -3 $job compare` 加同样的参数。XYZ 坐标单位为 Å，`r2SCAN-3c` 自带基组，省略 `--basis`。两份结果通过时，从回显直接交付差值、方向、条件和两份原文的证据行。若已有目标几何和条件均匹配的合格结果，复用它，只对缺的一方用 `run`。

```powershell
$job = Join-Path $skillDir 'scripts/orca_job.py'
py -3 $job read --output './previous/job.out' --task optfreq --summary
py -3 $job run --xyz './A.xyz' --task sp --method PBE0 --basis def2-SVP --charge 0 --mult 1 --tightscf --cores 1 --maxcore-mb 192 --out-dir './jobs/A' --summary
```

`run` 和 `read` 的摘要及完整 `result.json` 均用 `evidence.<记录名>.line` 定位原文。

- **已有输出**。只问解释、诊断或现有证据是否充分时，仅用 `read`。按问题选 `--task sp|opt|freq|optfreq|tddft`。退出状态 1 时仍读摘要，用具体失败行、缺项和已成立的结论回答。外部输出缺少匹配回执时，ORCA 进程退出码保留未知。SCF 失败时，能量行不能作为收敛能量交付。
- **优化与极小点**。只问收敛可用 `--task opt` 核对收敛标记及最终结构。问极小点则查 `optfreq`，分别判断优化、频率完整性和虚频。收敛优化缺频率时可交付优化结论，极小点为未知。已授权完成计算时才从该次收敛的最终坐标补 `freq`，核对模型、元素顺序和坐标，引用两次作业。
- **光谱**。用 `--summary --mode N` 定位 ORCA 模式和 IR 强度，用 `--summary --root N` 定位电偶极吸收表中的跃迁。闭壳层单重态 TD-DFT 用 `run --input './vertical.inp' --out-dir './jobs/vertical' --summary`，在原生输入内指定资源、根数、TDA 与内嵌 XYZ。做键伸缩归属时，用同次 Hessian 和 [键位移分析说明](references/chemistry.md)。

ORCA 从 `--orca`、`ORCA_EXE` 或 PATH 定位。长作业跟踪原会话，中断后先查原进程和作业目录。交付时先给所求数值或判定，注明单位、方向、实际条件及来源，链接各自的原输出与证据行。部分 Windows 输出含 CRCRLF，行号按 Python 通用换行或 PowerShell `Get-Content` 核对，同时注明表名或原文标记便于在其他查看器定位。若摘要未覆盖题目所问的阈值或表格，只读相应原文，完整表可作为文件交付。
