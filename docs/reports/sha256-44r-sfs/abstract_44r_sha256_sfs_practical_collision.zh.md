# 44轮SHA-256实际半自由起始碰撞

## 摘要

我们给出了 SHA-256 压缩函数前 44 轮的一组实际半自由起始（Semi-Free-Start, SFS）碰撞，由自主智能体工作流（`AIMind`）独立构造并完成零依赖盲审验证。两个不同的 512 比特消息块共享同一个选定的 256 比特链接值，经过前 44 轮运算与 Davies–Meyer 前馈后产生完全一致的 256 比特输出。需要明确说明：本结果**并非** 44 轮 SHA-256 半自由起始碰撞的首次结果（not a first result），而是本团队借助自主智能体独立发现的一组实际碰撞。在同期工作中，清华大学于红波老师团队（Wishful Cryptanalysis 团队）[[WC26]](#ref-wc26) 近期公开了 44 轮与 45 轮 SHA-256 的实际半自由起始碰撞；与 [[WC26]](#ref-wc26) 所采用的双零内部消息扩展结构（$\Delta W_{12}=\Delta W_{13}=0$）不同，本结果采用无内部零差分的四字耦合级联路线（`QUAD-106`），工作状态在第 5 轮分叉，并在第 29 轮通过消息扩展中的单比特最高位（MSB）差分完成精确抵消，使后 14 轮（第 30–43 轮）保持全状态一致。

结合双奇偶校验重击者调度搜索（$\mathrm{SUM}=100.19/128$，$P_{\mathrm{cl}}=2^{-27.81}$）、无分支 16 状态 SWAR 寄存器进位动态规划、`W[12]` 进位钉扎与精确 `W[10]` 奇偶校验动态规划，本团队在单张 NVIDIA GeForce RTX 3060 GPU 上耗时 **738.811 秒**（跨越 74 个 Mega-Leaf）完成了实际碰撞构造。

## 同期工作（Concurrent Work）

本组 44 轮碰撞是我们通过自主智能体独立发现的一组实际半自由起始碰撞，不主张“首次突破”。我们在此特别致谢并参考了**清华大学于红波老师团队（Wishful Cryptanalysis 团队，`DayanCryptoLab/WishfulCryptanalysis`，2026 年 12 月）** [[WC26]](#ref-wc26) 公布的 44 轮与 45 轮 SHA-256 半自由起始碰撞结果。在对照结构后可见，两者虽具有相同的外层窗口参数（前 5 轮零差分、第 29 轮 MSB 抵消、后 14 轮零差分），但内部差分构造路线显著不同：

- **清华大学于红波老师团队（Wishful Cryptanalysis）44 轮结果 [[WC26]](#ref-wc26)**：在消息扩展内部引入连续两轮零差分（$\Delta W_{12}=\Delta W_{13}=0$），使活跃消息字减少至 15 个（`[5..11, 14..20, 29]`），显著解耦中段消息扩展约束。
- **本工作（`AIMind` 自主智能体 `QUAD-106` 路线）[[AIM44]](#ref-aim44)**：保持 $W_5\ldots W_{20}$ 全部 16 个消息字连续活跃（无内部零差分），取 $\Delta W_{13}=+8$、$\Delta W_{12}=\texttt{0xeffe0001}$、$\Delta W_{11}=-2^{21}$、$\Delta W_{10}=\texttt{0xeefc2008}$，通过 GPU 寄存器进位 DP 直接求解四字耦合闭合系统，独立构造出 44 轮实际碰撞。

## 结果对比概览

下表中的所有结果均在同一选定链接值下比较全部 256 比特输出；各工作覆盖的阶段、路线结构与硬件平台不同。

| 工作 | 轮数 | 报告耗时与范围 | 碰撞证据 |
| --- | ---: | --- | --- |
| Mendel 等 [[MNS13]](#ref-mns13)，EUROCRYPT 2013 | 38 | 单 CPU 约 8 小时（路线与碰撞对） | Table 8 碰撞对 |
| Li 等 [[LLW23]](#ref-llw23)，ePrint 2023 | 39 | 120 线程约 3 小时 | 早期预印本 |
| Li 等 [[LLW24]](#ref-llw24)，EUROCRYPT 2024 | 39 | 给定路线后 26 线程 120 秒 | Table 5 碰撞对 |
| AIMind [[AIM26]](#ref-aim26)，2026 | 40 | 最多 4 张 L20 GPU，三阶段 444.304 秒 | 报告 12 组，公开 1 组 |
| AIMind [[AIM43]](#ref-aim43)，2026 | 43 | 单张 RTX 3060 端到端 294.15 秒（$p=4, L=10$） | 完整 43 轮碰撞对 |
| Wishful Cryptanalysis（清华大学于红波老师团队）[[WC26]](#ref-wc26)，2026 年 12 月 | 44 / 45 | 同期工作（$\approx 2^{36}\,E_{44}$，双零内部消息扩展路线） | 公开 44 轮与 45 轮碰撞对 |
| **AIMind [[AIM44]](#ref-aim44)（本工作，自主智能体独立发现）** | **44** | **单张 RTX 3060 实测搜索 738.811 秒（$p=5, L=10$，`QUAD-106`）** | **提供完整 44 轮碰撞对** |

其中 738.811 秒覆盖单张 RTX 3060 上的在线 44 轮碰撞搜索全过程（不含可复用的 360 秒 GPU 调度筛选与不足 1 秒的最终 CPU 验证）。各阶段实测开销与算力折算详见[复杂度与耗时分解表](../../../HashCollision/sha2/sha256-44r-sfs/tables/complexity_breakdown.md)。

## 代表性碰撞对

本碰撞采用 [[FIPS]](#ref-fips) 定义的前 44 轮（第 0 至第 43 轮，常数 $K_0,\ldots,K_{43}$）及逐字模加前馈。每个消息块包含 16 个大端序 32 比特字，直接输入压缩函数而不加填充；共享链接值为本对碰撞所选定。标准 SHA-256 使用固定初始值、填充规则与 64 轮迭代。

**共享链接值 $H$（256 比特）**

```text
070b4353d7198ea3 c079f673941e72af c079457572496040 d9009378a8d7e24b
```

**消息块 $M_1$（512 比特）**

```text
c420c8361f4bf618 a67299ab101de72e 4a8032b1a1edfa64 e7adc2567c386707
990bd91289bb027f 52893dce54e99b3e d947e574966edc01 4ef5e75af56e6866
```

**消息块 $M_2$（512 比特）**

```text
c420c8361f4bf618 a67299ab101de72e 4a8032b17ba40cf4 7e7a2dfb245832df
dc97dd5a557e6aff 41855dd654c99b3e c945e575966edc09 009dfa1dc0cbf0b9
```

**共同压缩输出（256 比特）**

```text
7590933fc32a5d6a de348abb09dcf7c3 bba4e3dd716d7de1 bb63ca6f78e577b7
```

空格用于分隔 8 字节分组。两个消息块的前 5 个字完全相同，其余 11 个字不同，满足

$$
\mathrm{CF}_{44}(H,M_1)=\mathrm{CF}_{44}(H,M_2), \qquad M_1\ne M_2.
$$

若将本对消息继续向后多运行 1 轮（第 45 轮，轮次索引 44），下一消息扩展字 $W_{44}$ 的异或差分为 `11002000`，两路 45 轮压缩输出随即分离。

[验证脚本](../../../HashCollision/sha2/sha256-44r-sfs/verification/verify_collisions.py) · [机读碰撞见证](../../../HashCollision/sha2/sha256-44r-sfs/evidence/R44_CASCADE_COLLISION_WITNESS.json) · [实验验证细节](../../../HashCollision/sha2/sha256-44r-sfs/tables/experimental_validation.md)

解压结果包后，在目录根路径下使用 Python 3.8 及以上版本运行如下命令（仅依赖 Python 标准库）：

```bash
python verification/verify_collisions.py
```

校验通过后将打印四行 `PASS` 以及上述共同输出，依次核验标准 64 轮自检、见证文件 SHA-256、文档十六进制字段一致性、前 44 轮状态演化与第 45 轮分离边界。

## 图表索引

![工作状态在第 5 轮分叉并在第 29 轮重新汇合。](figures/technical_route.png)

**图 1.** $S_i$ 表示进入第 $i$ 轮之前的工作状态，$S_{44}$ 为前馈前的终态。黄色带状区域表示两路状态存在差分的区间；绿色区域标记第 29 轮的抵消过程，即 $W_{29}$ 的最高位差分 `80000000` 与寄存器 $h$ 中残留差分 `80000000` 模 $2^{32}$ 归零。

[矢量图 PDF](../../../HashCollision/sha2/sha256-44r-sfs/figures/technical_route.pdf) · [可编辑 TikZ](../../../HashCollision/sha2/sha256-44r-sfs/figures/technical_route.tex) · [比特级差分热图](../../../HashCollision/sha2/sha256-44r-sfs/evidence/r44_differential_trail_viz.png)

- [表 1. 已有与同期结果对比](../../../HashCollision/sha2/sha256-44r-sfs/tables/results_comparison.md)
- [表 2. 构造阶段与计算开销](../../../HashCollision/sha2/sha256-44r-sfs/tables/complexity_breakdown.md)
- [表 3. 实验验证与本地复现](../../../HashCollision/sha2/sha256-44r-sfs/tables/experimental_validation.md)
- [表 4. 逐轮差分详情](../../../HashCollision/sha2/sha256-44r-sfs/tables/trail_comparison.md)

## 参考文献

- <a id="ref-mns13"></a>**[MNS13]** Florian Mendel, Tomislav Nad and Martin Schläffer. *Improving Local Collisions: New Attacks on Reduced SHA-256*. EUROCRYPT 2013, LNCS 7881, §6.3 and Tables 5 and 8. [Publisher](https://doi.org/10.1007/978-3-642-38348-9_16) · [Paper](https://pure.tugraz.at/ws/portalfiles/portal/2784802/sha2eurocrypt.pdf)
- <a id="ref-llw23"></a>**[LLW23]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on RIPEMD-160 and SHA-256*. Cryptology ePrint Archive, 2023/285, abstract. [Preprint](https://eprint.iacr.org/2023/285)
- <a id="ref-llw24"></a>**[LLW24]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on SHA-2*. EUROCRYPT 2024, Part I, pp. 158-186. [Publisher](https://doi.org/10.1007/978-3-031-58716-0_6) · [Paper](https://eprint.iacr.org/2024/349.pdf)
- <a id="ref-fips"></a>**[FIPS]** National Institute of Standards and Technology. *Secure Hash Standard (SHS)*. FIPS 180-4, August 2015, §§4.2.2 and 6.2.2. [Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- <a id="ref-aim26"></a>**[AIM26]** AIMind. *40-Step SHA-256 Semi-Free-Start Collision via Three-Level Rotation-Free LSB-to-MSB Algebraic Cascade*. Release 1796729139_880dc8, 16 December 2026.
- <a id="ref-aim43"></a>**[AIM43]** AIMind. *43-Step SHA-256 Semi-Free-Start Collision via Shift-Invariant Backward Cascade, Minimum-Weight $\sigma_0^{-1}$ Pinning, and 160-State Register Carry-DP*. Release 2026-12-23.
- <a id="ref-wc26"></a>**[WC26]** Hongbo Yu, Guoxiao Liu, Keting Jia, Xiaoyun Wang 等（清华大学大衍密码实验室 / Wishful Cryptanalysis 团队）. *Practical Semi-Free-Start Collisions on 44- and 45-Round SHA-256*（同期工作）. 2026 年 12 月. [GitHub 仓库](https://github.com/DayanCryptoLab/WishfulCryptanalysis)
- <a id="ref-aim44"></a>**[AIM44]** AIMind. *44-Step SHA-256 Semi-Free-Start Collision via No-Interior-Zero QUAD-106 Cascade, 16-State SWAR Carry-DP, and Multi-Coset Mega-Leaf Scanning*. Release 2026-12-26. [运行摘要](../../../HashCollision/sha2/sha256-44r-sfs/evidence/sha256_44step_sfs_collision_summary.md) · [盲审报告](../../../HashCollision/sha2/sha256-44r-sfs/evidence/blind_audit_report_r44.md) · [碰撞对](../../../HashCollision/sha2/sha256-44r-sfs/evidence/R44_CASCADE_COLLISION_WITNESS.json)
