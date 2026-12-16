window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["monolith64-3r-sponge-sfs"] = {
  source: "HashCollision/monolith/monolith64-3r-sponge-sfs/abstract_3r_monolith64_sponge_sfs_practical_collision.md",
  markdown: {
    zh: `## 海绵模式的半自由起始碰撞

在半自由起始（SFS）模型下，两条不同的单块消息共用一个可选择的初始容量值。经过 3 轮 Monolith-64 置换，两条消息的 **256 比特摘要完全一致**。实验给出了两对碰撞，分别采用按 3 轮实例生成的常数和从 6 轮实例截取的常数。

## 同为 3 轮，复杂度降低 55.96 比特

下表按相同的稠密 Gröbner 基模型比较两项 3 轮半自由起始攻击，矩阵乘法指数均取 $\\omega=2.37$。

| 工作 | 有限域运算次数 | 结果 |
| --- | ---: | --- |
| [Liu 等，ToSC 2024](https://doi.org/10.46586/tosc.v2024.i4.97-137) | $2^{116.7}$ | 理论估计 |
| 本工作 | $2^{60.74}$ | **2 对实际碰撞** |

复杂度指数从 116.7 降到 60.74，相差 55.96 比特。实际实验采用稀疏求解方法，第一阶段耗时 12.1 分钟，第二阶段每对碰撞约需 2 小时，内存用量为 36.6 至 44.6 GB。

## 碰撞结构

每条消息占据状态中的 8 个字，共用的初始容量值占据另外 4 个字。图中标出了两条消息从输入到输出的差分变化。

![Monolith-64 海绵模式的 3 轮半自由起始碰撞示意图](figures/monolith64_3r_sponge_sfs_geometry.png)

## 碰撞验证

下载本页的结果包并解压，在 \`monolith64-3r-sponge-sfs\` 目录中运行以下命令。程序会验证所有碰撞样例，并逐项核对报告中的示例与数据文件。

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_monolith64_sponge_sfs_practical_collision.md
\`\`\``,
    en: `## Semi-free-start collision in sponge mode

In the semi-free-start (SFS) model, two distinct one-block messages share a chosen initial capacity. After three rounds of Monolith-64, their **256-bit digests match in full**. One pair uses round constants derived for three rounds. The other uses a truncated six-round schedule.

## A 55.96-bit reduction at three rounds

Both estimates use the same dense Gröbner basis model with matrix multiplication exponent $\\omega=2.37$ for the three-round SFS attack.

| Work | Field operations | Result |
| --- | ---: | --- |
| [Liu et al., ToSC 2024](https://doi.org/10.46586/tosc.v2024.i4.97-137) | $2^{116.7}$ | Theoretical estimate |
| This work | $2^{60.74}$ | **2 practical collision pairs** |

The exponent drops from 116.7 to 60.74, a difference of 55.96 bits. The experiments used a sparse solver. Stage 1 took 12.1 minutes and Stage 2 took about two hours per pair, using 36.6 to 44.6 GB of memory.

## Collision structure

The message fills eight state words. The remaining four words hold the shared initial capacity. The figure traces the differences between the two inputs through the three rounds.

![Three-round semi-free-start collision on the Monolith-64 sponge](figures/monolith64_3r_sponge_sfs_geometry.png)

## Verification

Download and extract the ZIP on this page. Run the following command in \`monolith64-3r-sponge-sfs\` to verify all stored pairs and check the examples in the report against the data file.

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_monolith64_sponge_sfs_practical_collision.md
\`\`\``,
  },
};
