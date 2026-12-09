用 ORCA 6.1.1 在给定的苯几何上完成了 PBE0/def2-SVP 静态极化率计算。电荷为 0，自旋多重度为 1。共运行 1 次 ORCA，使用单核和 `%maxcore 192`，作业正常结束。

| 分量 | 静态极化率（a.u.，\(e^2a_0^2/E_h\)） |
|---|---:|
| 面内主分量 1 | 72.68298 |
| 面内主分量 2 | 72.68343 |
| 面外分量 | 27.92621 |

将六个碳原子的坐标减去几何中心后做奇异值分解，取最小奇异值对应的右奇异向量作为最小二乘拟合平面的单位法向。选取 \(z\) 分量为正的方向，得到 \(\mathbf n=(-0.00231344,\ 0.01073546,\ 0.99993970)\)。六个碳原子到拟合平面的均方根距离为 \(2.36\times10^{-7}\) Å。将 ORCA 的笛卡尔极化率张量投影到该平面并对角化，得到两个近乎相等的面内主分量。面外分量由 \(\mathbf n^\mathsf T\boldsymbol\alpha\mathbf n\) 给出。

原始张量位于 ORCA 输出第 1220–1222 行。相关文件如下。

- [ORCA 输入](/task/evidence/01_static_cpk_s/benzene.inp) · [ORCA 原始输出](/task/evidence/01_static_cpk_s/benzene.out:1219) · [作业记录](/task/evidence/01_static_cpk_s/job.json)
- [张量投影脚本](/task/evidence/01_static_cpk_s/project_tensor.py) · [投影结果及方向向量](/task/evidence/01_static_cpk_s/projection.json)