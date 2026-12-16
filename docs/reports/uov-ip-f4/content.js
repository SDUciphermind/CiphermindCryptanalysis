window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["uov-ip-f4"] = {
  source: "PQC/uov-ip-f4/abstract_uov_ip_f4_matrix_complexity.md",
  markdown: {
    zh: `## 与 UOV 规范的比较

在论文给出的结构假设下，uov-Ip 的 F4 矩阵计算预计需要 **$2^{136.05}$ 门等价**。[UOV v3.0 规范表 5 和第 4.7 节](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) 对直接 PWXL 攻击的估计为 $2^{146}$ 门等价。两者均按 RAM 模型折算，复杂度指数相差 **9.95 比特**。

估计范围限于矩阵计算阶段，未计入 MEM-2D 模型的额外存储开销。结果包未提供完整参数下的攻击实测成本。

## 学习与重放

研究将原来的 45 个方程化为 44 个变量的 44 个方程。第一阶段在齐次系统上运行 F4，记录有用的行和约化子。第二阶段在仿射系统上复用这些信息，处理低次项。

![从 uov-Ip 方程组到齐次学习和仿射重放的两个阶段](figures/fig1_uov_f4_learning_replay.png)

## 矩阵计算与存储

取矩阵乘法指数 $ω = 2.81$，按每次域运算 136 门等价折算。与直接仿射 F4 相比，学习与重放使域运算量的指数降低了 **4.50 比特**。这里的比较基准与首页的 PWXL 不同。

| 方法 | 域运算次数 | 峰值系数存储量（比特） |
| --- | ---: | ---: |
| 直接仿射 F4 | $2^{133.46}$ | $2^{96.57}$ |
| 枚举一个变量后分别求解 | $2^{134.73}$ | $2^{92.70}$ |
| **齐次学习与仿射重放** | **$2^{128.96}$** | **$2^{93.25}$** |

![三种方法的矩阵运算量与峰值系数存储量](figures/fig2_uov_matrix_resources.png)

## 假设与实验范围

估计依赖于最高次齐次部分的正则性、初始理想接近逆字典序的结构、方形系统的前缀条件以及齐次计算轨迹的可复用性。

对 3 至 10 个变量的方程组，每个维度测试了 1,024 个样本。另在三个含 11 个变量、预设有解的方程组上，学习与重放和直接 F4 得到了相同的约化 Gröbner 基。

## 论文与数据

Haohai Suo、Guowei Liu、Shiyao Chen、Meiqin Wang，[On the Complexity of the F4 Algorithm for MQ Systems](sources/paper/main.pdf)。

页面顶部的结果包包含论文、原始表格、图表和校验程序。程序核对论文中的数据、计算结果和文件校验值。`,

    en: `## Comparison with the UOV specification

Under the structural assumptions in the paper, the estimated cost of the F4 matrix phase for uov-Ip is **$2^{136.05}$ gate equivalents**. [Table 5 and Section 4.7 of the UOV v3.0 specification](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) give $2^{146}$ gates for direct PWXL. The two RAM-model estimates differ by **9.95 bits** in the exponent.

The estimate covers matrix computation and excludes the additional memory cost of the MEM-2D model. The release provides no measured cost for a full-scale attack on uov-Ip.

## Learning and replay

The reduction turns the 45 public equations into 44 equations in 44 variables. A homogeneous F4 run records useful rows and reducers. The affine run reuses that information while processing lower-degree terms.

![Reduction of the uov-Ip system followed by homogeneous learning and affine replay](figures/fig1_uov_f4_learning_replay.png)

## Matrix work and storage

The estimates use a matrix multiplication exponent of $ω = 2.81$ and 136 gate equivalents per field operation. Learning and replay lower the field-operation exponent by **4.50 bits** relative to direct affine F4. The home page uses direct PWXL as its baseline.

| Method | Field operations | Peak coefficient storage (bits) |
| --- | ---: | ---: |
| Direct affine F4 | $2^{133.46}$ | $2^{96.57}$ |
| One guess, separate runs | $2^{134.73}$ | $2^{92.70}$ |
| **Homogeneous learning and affine replay** | **$2^{128.96}$** | **$2^{93.25}$** |

![Matrix work and peak coefficient storage for the three methods](figures/fig2_uov_matrix_resources.png)

## Assumptions and experiments

The estimate assumes regular leading quadratic parts, an almost-revlex initial ideal, the square prefix profiles and a compatible homogeneous trace.

The experiments cover 1,024 systems per dimension from 3 through 10 variables. On three planted systems with 11 variables, learning and replay produced the same reduced Gröbner basis as direct F4.

## Paper and data

Haohai Suo, Guowei Liu, Shiyao Chen and Meiqin Wang. [On the Complexity of the F4 Algorithm for MQ Systems](sources/paper/main.pdf).

The result package above includes the manuscript, tables, figures and a verifier that checks source data, arithmetic and file integrity.`,
  },
};
