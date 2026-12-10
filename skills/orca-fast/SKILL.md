---
name: orca-fast
description: 在 Windows 上用本机 ORCA 快速完成条件明确的量化计算，或只读核查已有输出。适用于固定几何能差、优化收敛、极小点、频率与单重态激发谱等需要数值及原始证据的请求。
---

# ORCA Fast

## 两份 XYZ 的气相固定几何能差

两者都需新算时，用一次 `compare --summary`。它顺序运行两个单点，逐一核对实际几何、方法、电荷、自旋、SCF 及终止状态。令 A 为参照、B 为待比较结构，返回 E(B) − E(A)。

```python
import os, subprocess, sys
from pathlib import Path

job = Path(os.environ["SKILL_DIR"]) / "scripts/orca_job.py"
subprocess.run([sys.executable, str(job), "compare", "--summary", "--a", "A.xyz", "--b", "B.xyz",
                "--method", "PBE0", "--basis", "def2-SVP", "--charge", "0", "--mult", "1",
                "--cores", "1", "--maxcore-mb", "192", "--out-dir", "jobs/comparison"])
```

替换为题给的文件、条件和资源。XYZ 用 Å。复合方法如 r2SCAN-3c 省略 `--basis`。成功回显包含有符号能差、单位、每份实际输入和回执路径，以及从原始输出摘取的 SCF、能量和终止行。直接用这些原文和行号作答即可。只有所问证据缺失时才另查对应文件。某一方失败时交付缺项及已成立的结论。

## 已有输出或单个作业

PowerShell 中令 `$job = Join-Path $skillDir 'scripts/orca_job.py'`，其中 `$skillDir` 为安装目录。按物理量选 `--task sp|opt|freq|optfreq|tddft`。

```powershell
py -3 $job read --output './previous/job.out' --task optfreq --summary
py -3 $job run --xyz './A.xyz' --task sp --method PBE0 --basis def2-SVP --charge 0 --mult 1 --tightscf --cores 1 --maxcore-mb 192 --out-dir './jobs/A' --summary
```

- 核查已有输出仅用 `read`。能差计算可复用几何及条件匹配的合格结果，只为缺的一方提交作业。退出状态 1 时按摘要给失败证据。SCF 失败后的能量不能作收敛能量。外部输出缺少匹配回执时，进程退出码未知。
- 优化收敛看收敛标记及最终坐标。极小点还需完整频率和虚频判定。缺频率时可报告优化结论。若用户要求补算，从同一收敛构型按原条件补 `freq`，核对元素顺序及坐标，引用两份输出。
- IR 用 `--summary --mode N`，电偶极吸收用 `--summary --root N`。闭壳层单重态 TD-DFT 用 `run --input vertical.inp --out-dir jobs/vertical --summary`，输入指定资源、根数、TDA 和内嵌 XYZ。键伸缩归属见[键位移分析说明](references/chemistry.md)。

“更稳定”若可能指电子能或平衡比例，先问清所求量和必要条件。变更已指定的条件须经用户同意。用 `--orca`、`ORCA_EXE` 或 PATH 定位 ORCA。长作业跟踪原会话，中断先核对原进程。交付所求结果、单位、实际条件和原文位置。`run/read` 通过 `evidence.<记录名>.line` 指向原文，Windows CRCRLF 输出按通用换行定位，可同时给出标记名。
