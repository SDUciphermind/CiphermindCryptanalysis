window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["monolith64-3r-comp"] = {
  source: "HashCollision/monolith/monolith64-3r-comp/abstract_3r_monolith64_compression_practical_collision.md",
  markdown: {
    zh: `## 压缩函数的 3 轮碰撞

两组不同的输入分别经过 3 轮 Monolith-64 置换和前馈运算后，输出的 4 个 64 比特字全部相同。这是 **256 比特完整碰撞**。二合一压缩函数直接接收左右两个输入块，无需初始向量。

## 与此前结果的比较

| 工作 | 轮数 | 结果 |
| --- | ---: | --- |
| [Bak 等，ToSC 2025](https://doi.org/10.46586/tosc.v2025.i3.337-367) | 2 | 理论碰撞，估计需要 $2^{32.02}$ 次有限域运算 |
| 本工作 | **3** | **10 对实际碰撞**，每对耗时 4.9 至 7.0 秒 |

两项工作针对相同的压缩函数。本工作将覆盖范围增加了 1 轮，并给出了可独立验证的输入对。实验在一台服务器上完成，内存用量不超过 64 MB。

## 两种轮常数设置

按 3 轮实例生成常数和截取 6 轮实例的前 3 轮常数，分别得到 5 对碰撞。下图展示两组输入的差分在 3 轮置换中的传播，以及前馈运算后输出相等的条件。

![Monolith-64 压缩函数的 3 轮碰撞示意图](figures/monolith64_3r_compression_geometry.png)

## 碰撞验证

下载本页的结果包并解压，在 \`monolith64-3r-comp\` 目录中运行以下命令。程序会验证所有碰撞样例，并逐项核对报告中的示例与数据文件。

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_monolith64_compression_practical_collision.md
\`\`\``,
    en: `## A collision on the 3-round compression function

Two distinct input pairs produce the same four 64-bit words after three rounds of Monolith-64 and feed-forward. All **256 output bits** match. The 2-to-1 compression function takes two input blocks and has no initialization vector.

## Comparison with prior work

| Work | Rounds | Result |
| --- | ---: | --- |
| [Bak et al., ToSC 2025](https://doi.org/10.46586/tosc.v2025.i3.337-367) | 2 | Theoretical collision at an estimated $2^{32.02}$ field operations |
| This work | **3** | **10 practical collision pairs** in 4.9 to 7.0 seconds per pair |

The result extends the same compression function by one round and supplies independently verifiable inputs. The experiments ran on one server using at most 64 MB of memory.

## Two round-constant schedules

Five pairs use constants generated for the three-round instance. The other five use the first three rounds of the six-round schedule. The figure shows how differences propagate through the permutation and cancel after feed-forward.

![Three-round collision on the Monolith-64 compression function](figures/monolith64_3r_compression_geometry.png)

## Verification

Download and extract the ZIP on this page. Run the following command in \`monolith64-3r-comp\` to verify all stored pairs and check the examples in the report against the data file.

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_monolith64_compression_practical_collision.md
\`\`\``,
  },
};
