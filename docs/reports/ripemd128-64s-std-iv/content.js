window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["ripemd128-64s-std-iv"] = {
  source: "HashCollision/ripemd/ripemd128-64s-std-iv/WEB_CARD_SUMMARY.md",
  markdown: {
    zh: `## 标准初始值下的碰撞

本项研究针对使用标准初始值的 RIPEMD-128 哈希函数，覆盖全部 **64 步**。在不限制内存的条件下，报告估计找到一对具有相同 128 比特摘要的消息，平均需要 **$2^{61.51}$ 次压缩函数计算**。与通用生日界 $2^{64}$ 相比，复杂度降低了 **2.49 比特**。

[Lu 等人（ToSC 2025，表 13）](https://doi.org/10.46586/tosc.v2025.i2.16-33) 给出了 54 步 RIPEMD-128 的实际碰撞对。本项理论分析多覆盖 10 步，**尚未给出全 64 步的实际碰撞对**。

此前的 64 步实际半自由起始碰撞允许选择两条消息共用的初始链值。本项研究固定使用算法规定的初始值，并按标准规则完成消息填充。

## 不同内存条件下的估计复杂度

两种方案分别使用 3 个或 2 个数据块。两条等长消息经过所有数据块后，链值之差在理论构造中降为零。随后，两条消息追加相同的填充块。表中的计算量以完整的 64 步压缩函数运算为单位。

| 数据块 | 内存条件 | 预计计算量 | 较生日界降低 |
| :--- | :--- | ---: | ---: |
| 3 块 | 不限 | **$2^{61.51}$** | **2.49 比特** |
| 3 块 | $M ≤ T$ | $2^{61.52}$ | 2.48 比特 |
| 3 块 | 64 GB | $2^{61.70}$ | 2.30 比特 |
| 3 块 | 1 MB | $2^{62.09}$ | 1.91 比特 |
| 3 块 | 少于 10 KB | $2^{62.48}$ | 1.52 比特 |
| 2 块 | 不限 | $2^{61.85}$ | 2.15 比特 |

每个块为 64 字节。计入末尾的填充块后，两种方案的总长度分别为 256 字节和 192 字节。

## 公开材料与验证范围

下载并解压结果包，在包含 README.md 的目录下运行以下命令。

\`\`\`bash
python -B verify/verify_all.py
\`\`\`

脚本用 9 组标准测试向量核对 RIPEMD-128 参考实现，并检查以上 6 个估计值是否均低于 $2^{64}$。独立验证这些估计值的推导还需要完整的差分路径与复杂度分析，作者计划随论文公开这些材料。`,
    en: `## Collision under the standard IV

The analysis covers **all 64 steps** of the RIPEMD-128 hash function with its prescribed initial value. With unrestricted memory, the report estimates an expected cost of **$2^{61.51}$ compression function evaluations** to find two distinct messages with the same 128-bit digest. This is **2.49 bits below** the generic birthday bound of $2^{64}$.

[Lu et al. (ToSC 2025, Table 13)](https://doi.org/10.46586/tosc.v2025.i2.16-33) published a practical collision pair for 54-step RIPEMD-128. The theoretical analysis covers 10 additional steps. **The report provides no concrete 64-step collision pair under the standard IV.**

The earlier practical 64-step semi-free-start collision allowed the researchers to choose a common initial chaining value. Here the hash function uses its fixed standard IV and standard message padding.

## Estimated cost by memory budget

The two variants use three or two data blocks. In the proposed construction, the chaining values for two equal-length messages coincide after the last data block. Both messages then receive the same padding block. The table measures work in full 64-step compression function evaluations.

| Data blocks | Memory | Expected work | Bits below birthday bound |
| :--- | :--- | ---: | ---: |
| 3 | Unrestricted | **$2^{61.51}$** | **2.49** |
| 3 | $M ≤ T$ | $2^{61.52}$ | 2.48 |
| 3 | 64 GB | $2^{61.70}$ | 2.30 |
| 3 | 1 MB | $2^{62.09}$ | 1.91 |
| 3 | Under 10 KB | $2^{62.48}$ | 1.52 |
| 2 | Unrestricted | $2^{61.85}$ | 2.15 |

Each block contains 64 bytes. Including the final padding block, the two variants process 256 and 192 bytes, respectively.

## Public materials and verification

Extract the result package and run this command in the directory containing README.md.

\`\`\`bash
python -B verify/verify_all.py
\`\`\`

The script checks the RIPEMD-128 reference implementation against nine standard test vectors and confirms that all six listed estimates are below $2^{64}$. Independent verification of the estimates requires the full differential characteristics and cost analysis, which the authors plan to release with the paper.`,
  },
};
