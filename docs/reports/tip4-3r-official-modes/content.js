window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["tip4-3r-official-modes"] = {
  source: "HashCollision/tip4/tip4-3r-official-modes/abstract_3r_tip4_official_modes_practical_collision.md",
  markdown: {
    zh: `## 两种模式均得到 256 比特完整碰撞

[Liu 等，ToSC 2024](https://doi.org/10.46586/tosc.v2024.i4.97-137) 在 3 轮 Tip4 定长模式下给出了实际近碰撞，4 个摘要字中有 2 个相同。论文对完整碰撞给出的理论估计为 $2^{66.8}$ 次有限域运算，未涉及变长模式。本工作在相同轮数下，分别给出定长和变长模式的实际完整碰撞。

| 模式 | 此前实际结果 | 本工作 | 实验耗时 |
| --- | --- | --- | ---: |
| 定长 | 2 个摘要字相同 | **4 个摘要字全部相同** | 10.9 小时 |
| 变长 | 上述论文未涉及 | **4 个容量字相同，导出完整碰撞** | 7.1 小时 |

## 定长模式

两条不同的消息各包含 12 个字，初始容量固定为 $(1,1,1,1)$。经过 3 轮置换后，两个 256 比特摘要完全一致。

![3 轮 Tip4 定长模式的完整碰撞](figures/tip4_3r_fixed_iv_geometry.png)

## 变长模式

从全零初始容量出发，两个不同的首块在吸收后得到相同的 4 个容量字，形成内部碰撞。由于后续消息块会覆盖速率部分，追加任意相同的后缀并完成填充后，两条消息都会产生相同的完整摘要。

验证程序分别检查了长度为 0、1、12 和 25 个字的公共后缀。四次检查中，两条消息最终状态的 16 个字均逐一相同。

![3 轮 Tip4 变长模式的内部碰撞](figures/tip4_3r_varlen_inner_geometry.png)

## 碰撞验证

下载本页的结果包并解压，在 \`tip4-3r-official-modes\` 目录中运行以下命令。程序会验证所有碰撞样例，并逐项核对报告中的示例与数据文件。

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_tip4_official_modes_practical_collision.md
\`\`\``,
    en: `## Full 256-bit collisions in both modes

[Liu et al., ToSC 2024](https://doi.org/10.46586/tosc.v2024.i4.97-137) reported a practical near-collision on fixed-length 3-round Tip4. Two of the four digest words matched. They estimated $2^{66.8}$ field operations for a full collision and did not analyze variable-length inputs. This work gives practical full collisions at three rounds in both modes.

| Mode | Previous experiment | This work | Runtime |
| --- | --- | --- | ---: |
| Fixed length | 2 matching digest words | **All 4 digest words match** | 10.9 h |
| Variable length | Not studied in that paper | **4 matching capacity words yield a full collision** | 7.1 h |

## Fixed-length mode

Two distinct 12-word messages start from the same fixed capacity $(1,1,1,1)$. All 256 digest bits match after three rounds.

![Full collision on 3-round fixed-length Tip4](figures/tip4_3r_fixed_iv_geometry.png)

## Variable-length mode

Starting from a zero capacity, two distinct first blocks yield the same four capacity words. This inner collision extends to a full collision for any common suffix because subsequent blocks overwrite the rate portion of the state.

The verifier checks common suffixes of 0, 1, 12 and 25 words. In all four cases the final states match in all 16 words.

![Inner collision on 3-round variable-length Tip4](figures/tip4_3r_varlen_inner_geometry.png)

## Verification

Download and extract the ZIP on this page. Run the following command in \`tip4-3r-official-modes\` to verify all stored pairs and check the examples in the report against the data file.

\`\`\`bash
python3 -B verification/verify_collisions.py --markdown abstract_3r_tip4_official_modes_practical_collision.md
\`\`\``,
  },
};
