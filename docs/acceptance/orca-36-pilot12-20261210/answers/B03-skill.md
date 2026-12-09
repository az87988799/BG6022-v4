在给定苯结构上，用 ORCA 6.1.1 完成了 PBE0/def2-SVP 固定几何静态偶极响应计算。电荷为 0，自旋多重度为 1。

| 分量 | 静态极化率（a.u.） |
|---|---:|
| 面内主分量 1 | 72.672 |
| 面内主分量 2 | 72.683 |
| 面外分量 | 27.910 |

将 `input/benzene.xyz` 中六个碳原子的坐标去质心后作最小二乘平面拟合，取最小奇异值对应的方向为单位法向。选取 \(z\) 分量为正时，\(\mathbf n=(-0.00231344,\ 0.01073546,\ 0.99993970)\)。将 ORCA 输出的笛卡尔张量 \(\boldsymbol\alpha\) 投影到该平面并对角化，得到两个面内主分量。面外分量取 \(\mathbf n^{\mathsf T}\boldsymbol\alpha\mathbf n\)。[法向与投影记录](/task/jobs/static-response/plane-projection.json)

- 原始张量及单位见 `job.out` 第 1220–1223 行。三个电场方向的响应均已求解，作业在第 1342 行记录正常结束。[ORCA 原始输出](/task/jobs/static-response/job.out:1220) · [原始属性文件](/task/jobs/static-response/job.property.txt:348)
- 原生 ORCA 共启动一次，使用单核和 `%maxcore 192`。auto-orca 提交脚本在启动前拒绝了 `%elprop`，随后直接用原生 ORCA 执行同一份输入。[实际输入](/task/jobs/static-response/job.inp) · [作业记录](/task/jobs/static-response/run.json) · [提交脚本失败记录](/task/static-response-launch.txt)