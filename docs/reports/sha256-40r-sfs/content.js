window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["sha256-40r-sfs"] = {
  source: "HashCollision/sha2/sha256-40r-sfs/abstract_40r_sha256_sfs_practical_collision.md",
  markdown: {
    zh: `## 40 轮实际半自由起始碰撞

AIMind 给出了 SHA-256 压缩函数前 40 轮的一对实际碰撞。两个不同的 512 比特消息块共用一个选定的初始链值。经过 40 轮计算和前馈加法后，两个输出的 **256 个比特全部相同**。

半自由起始模型允许选择这个共同的初始链值。标准 SHA-256 使用规定的初始值，并对每个消息块执行 64 轮计算。

## 与此前结果的比较

| 工作 | 轮数 | 实际半自由起始碰撞 |
| --- | ---: | --- |
| [Li、Liu 和 Wang，EUROCRYPT 2024](https://doi.org/10.1007/978-3-031-58716-0_6) | 39 | 论文给出了完整的碰撞对 |
| AIMind | **40** | 实验报告了 12 对，结果包提供其中 1 对供独立验证 |

两项工作都要求两个消息块共用初始链值，且全部输出比特相同。在这一模型下，覆盖范围从 39 轮增加到 40 轮。

## 状态差分

图中轮号从 0 开始。两条计算路径在第 4 轮分开，第 25 轮结束时重新汇合，此后 14 轮的状态保持一致。对同一对输入再计算一轮，两个输出就会不同。

![SHA-256 的两条计算路径在第 25 轮结束时汇合，直到 40 轮计算结束都保持一致。](figures/technical_route.png)

## 验证碰撞对

下载并解压本页的结果包，在 \`aimind_40r_sha256_sfs\` 目录下用 Python 3.8 或更高版本运行以下命令。

\`\`\`bash
python -B verification/verify_collisions.py
\`\`\`

程序会核对报告中的初始链值和两个消息块，重新计算共同输出，再检查延长到 41 轮时两个输出是否不同。四项检查通过后均会显示 \`PASS\`。`,
    en: `## Practical semi-free-start collision

AIMind supplies a collision pair for the first 40 rounds of the SHA-256 compression function. Two distinct 512-bit message blocks share a chosen initial chaining value. After 40 rounds and feed-forward, **all 256 output bits agree**.

The semi-free-start model allows the choice of a common initial chaining value. Standard SHA-256 uses a prescribed initial value and runs 64 rounds per block.

## Comparison with prior work

| Work | Rounds | Practical semi-free-start collision |
| --- | ---: | --- |
| [Li, Liu and Wang, EUROCRYPT 2024](https://doi.org/10.1007/978-3-031-58716-0_6) | 39 | The paper gives a complete collision pair |
| AIMind | **40** | The experiment reports 12 pairs and supplies 1 for independent verification |

Both results require a shared initial chaining value and agreement on every output bit. Under these conditions, the result extends the published pair from 39 to 40 rounds.

## State differences

The figure numbers rounds from zero. The two states diverge in round 4, rejoin at the end of round 25 and agree for the remaining 14 rounds. Extending the same pair to 41 rounds produces distinct outputs.

![The two SHA-256 computations rejoin after round 25 and agree through the end of the 40-round computation.](figures/technical_route.png)

## Verify the collision pair

Extract the result package and run the following command from \`aimind_40r_sha256_sfs\` with Python 3.8 or later.

\`\`\`bash
python -B verification/verify_collisions.py
\`\`\`

The verifier checks the chaining value and both message blocks against the report, recomputes the shared output and checks that the outputs differ after 41 rounds. All four checks should print \`PASS\`.`,
  },
};
