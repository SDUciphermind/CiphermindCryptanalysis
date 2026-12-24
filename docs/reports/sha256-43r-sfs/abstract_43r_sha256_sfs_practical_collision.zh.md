# 43 轮 SHA-256 半自由起始碰撞

## 摘要

我们给出 SHA-256 压缩函数前 43 轮的一组实际半自由起始碰撞。两个不同的 512 比特消息块共用一个选定的链值，经前馈加法后得到相同的 256 比特输出。相对于 Li、Liu 和 Wang 在 EUROCRYPT 2024 的 39 轮结果 [[LLW24]](#ref-llw24)，增加了 4 轮；相对于此前 40 轮 FUSE-27 结果 [[AIM26]](#ref-aim26)，增加了 3 轮。在所提供的碰撞对中，两条计算路径从第 4 轮开始出现状态差分；第 28 轮的消息扩展字最高位差分抵消了最后一个寄存器差分，此后 14 轮状态相同。

构造采用移位不变的反向级联、最小权重 $\sigma_0^{-1}$ 固定条件、20 字节寄存器专用的 160 状态精确进位动态规划、多陪集 Mega-Leaf 扫描，以及 $312\times$ 代数预筛选。论文将三词闭合的状态规模从 $2^{96}$ 降至 $2^{22.05}$。报告称，在单张 NVIDIA GeForce RTX 3060 上，96 个 Mega-Leaf 的 GPU 搜索阶段共耗时 294.15 秒，并找到了本页提供的碰撞对。

## 结果概览

各项结果都让两个消息块共用一个选定的链值，并比较全部 256 个输出比特。下表中的耗时涉及不同任务和硬件；轮数是直接可比的指标。

| 结果 | 轮数 | 报告耗时与范围 | 碰撞证据 |
| --- | ---: | --- | --- |
| Mendel 等 [[MNS13]](#ref-mns13)，EUROCRYPT 2013 | 38 | 1 个 CPU 上约 8 小时，含差分路径与碰撞对 | 论文表 8 给出碰撞对 |
| Li 等 [[LLW23]](#ref-llw23)，ePrint 2023 | 39 | 120 个线程约 3 小时，搜索碰撞对 | 较早实验 |
| Li 等 [[LLW24]](#ref-llw24)，EUROCRYPT 2024 | 39 | 给定路径后，26 个线程约 120 秒 | 论文表 5 给出碰撞对 |
| AIMind [[AIM26]](#ref-aim26)，2026 | 40 | 最多 4 张 L20 GPU 的三个阶段共 444.304 秒 | 报告 12 对，提供其中 1 对 |
| 本工作中的 41 / 42 轮阶段结果 | 41 / 42 | 1 张 RTX 3060 上分别为 563.60 / 79.03 秒（$p=2,3$；$L=10$） | 均有独立审计记录 |
| **AIMind [[AIM43]](#ref-aim43)，43 轮结果** | **43** | **1 张 RTX 3060 上 294.15 秒**（$p=4, L=10$） | **提供 1 对完整碰撞对** |

294.15 秒包括同一张 RTX 3060 上的四个 GPU 搜索阶段，不包括一次性的 10.3 秒 CPU 消息扩展预处理和不足 1 秒的 CPU 最终验证。各阶段数据见[耗时分解](../../../HashCollision/sha2/sha256-43r-sfs/tables/complexity_breakdown.md)。

## 一组代表性碰撞对

本结果使用第 0 至 42 轮及常数 $K_0,\ldots,K_{42}$，并按 [[FIPS]](#ref-fips) 进行逐字前馈加法。每个消息块由 16 个大端 32 比特字组成，直接进入压缩函数，不做填充。链值由此碰撞对选定。标准 SHA-256 使用规定的初始值、填充和全部 64 轮。

**共同链值 $H$（256 比特）**

```text
3242fb7d0b2934df 9a12a154500b866f ad6413d8fac24889 d0fc57d39efd726b
```

**消息 $M_1$（512 比特）**

```text
e7db705d8ca3b9a9 291b5e84b22cd11b b4317e21ac14fb09 cda53932eb6af533
285574763c6e6f5f 7ac57184d959db64 9420cc0a5d035125 2db0346b000ec00d
```

**消息 $M_2$（512 比特）**

```text
e7db705d8ca3b9a9 291b5e84b22cd11b eb47291f89aa45c5 a9fe366c2a5a3bce
1df3a8827d5e4f5f f2c47184d959db60 f57ddfae66ab3fb8 4067070ed3c0bad1
```

**共同压缩输出（256 比特）**

```text
07c282f73240d54a 031830a8a1c8b93f 521dce16bafdc598 d9aa4ab178a4b891
```

空格只用于分隔 8 字节十六进制组。前 4 个消息字相同，其余 12 个不同。这组数据满足

$$
\mathrm{CF}_{43}(H,M_1)=\mathrm{CF}_{43}(H,M_2), \qquad M_1\ne M_2.
$$

同一组输入延长一轮后不再碰撞：下一消息扩展字的异或差分为 `2f006000`，两个 44 轮输出不同。

[验证程序](../../../HashCollision/sha2/sha256-43r-sfs/verification/verify_collisions.py) · [机器可读碰撞对](../../../HashCollision/sha2/sha256-43r-sfs/evidence/R43_CASCADE_COLLISION_WITNESS.json) · [实验说明](../../../HashCollision/sha2/sha256-43r-sfs/tables/experimental_validation.md)

解压结果包后，在 `aimind_43r_sha256_sfs` 目录运行以下命令。需要 Python 3.8 或更新版本，仅依赖标准库。

```bash
python verification/verify_collisions.py
```

成功时，程序会输出四项 `PASS` 和上面的共同输出。它核对简介与 JSON 中的链值、消息块及输出，重新计算碰撞，并检查 44 轮边界。

## 图表

![两条计算路径在第 4 轮分开，并在第 28 轮结束后重新汇合。](figures/technical_route.png)

**图 1.** $S_i$ 表示进入第 $i$ 轮前的状态，$S_{43}$ 在前馈加法之前。黄色部分表示两条路径的状态不同；绿色部分表示第 28 轮中 $W_{28}$ 的最高位差分抵消寄存器 $h$ 中最后一个差分。

[矢量图](../../../HashCollision/sha2/sha256-43r-sfs/figures/technical_route.pdf) · [可编辑 TikZ](../../../HashCollision/sha2/sha256-43r-sfs/figures/technical_route.tex) · [逐比特差分图](../../../HashCollision/sha2/sha256-43r-sfs/evidence/r43_differential_trail_viz.png)

- [表 1：结果比较](../../../HashCollision/sha2/sha256-43r-sfs/tables/results_comparison.md)
- [表 2：构造与计算开销](../../../HashCollision/sha2/sha256-43r-sfs/tables/complexity_breakdown.md)
- [表 3：实验与验证](../../../HashCollision/sha2/sha256-43r-sfs/tables/experimental_validation.md)
- [表 4：逐轮差分](../../../HashCollision/sha2/sha256-43r-sfs/tables/trail_comparison.md)

## 参考文献

- <a id="ref-mns13"></a>**[MNS13]** Florian Mendel、Tomislav Nad、Martin Schläffer，*Improving Local Collisions: New Attacks on Reduced SHA-256*，EUROCRYPT 2013，§6.3、表 5 与表 8。[出版社](https://doi.org/10.1007/978-3-642-38348-9_16) · [论文](https://pure.tugraz.at/ws/portalfiles/portal/2784802/sha2eurocrypt.pdf)
- <a id="ref-llw23"></a>**[LLW23]** Yingxin Li、Fukang Liu、Gaoli Wang，*New Records in Collision Attacks on RIPEMD-160 and SHA-256*，ePrint 2023/285。[预印本](https://eprint.iacr.org/2023/285)
- <a id="ref-llw24"></a>**[LLW24]** Yingxin Li、Fukang Liu、Gaoli Wang，*New Records in Collision Attacks on SHA-2*，EUROCRYPT 2024，第一部分，第 158–186 页。[出版社](https://doi.org/10.1007/978-3-031-58716-0_6) · [论文](https://eprint.iacr.org/2024/349.pdf)
- <a id="ref-fips"></a>**[FIPS]** 美国国家标准与技术研究院，*Secure Hash Standard (SHS)*，FIPS 180-4，2015 年 8 月。[标准](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- <a id="ref-aim26"></a>**[AIM26]** AIMind，*40-Step SHA-256 Semi-Free-Start Collision via Three-Level Rotation-Free LSB-to-MSB Algebraic Cascade*，2026 年 12 月 16 日发布。
- <a id="ref-aim43"></a>**[AIM43]** AIMind，*43-Step SHA-256 Semi-Free-Start Collision via Shift-Invariant Backward Cascade, Minimum-Weight $\sigma_0^{-1}$ Pinning, and 160-State Register Carry-DP*，2026 年 12 月 23 日发布。[实验摘要](../../../HashCollision/sha2/sha256-43r-sfs/evidence/sha256_43step_sfs_collision_summary.md) · [审计记录](../../../HashCollision/sha2/sha256-43r-sfs/evidence/blind_audit_report_r43.md) · [碰撞对](../../../HashCollision/sha2/sha256-43r-sfs/evidence/R43_CASCADE_COLLISION_WITNESS.json)
