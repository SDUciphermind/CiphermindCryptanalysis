window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["exact-euclidean-cvp"] = {
  source: "PQC/exact-euclidean-cvp/Exact_CVP_0776.tex",
  markdown: {
    zh: `## 时间复杂度

给定一个格和一个目标向量，精确欧氏 CVP 要求找出与目标欧氏距离最小的格点。如果有多个最近格点，返回其中一个即可。

[论文定理 1.1](Exact_CVP_0776.pdf) 给出的经典随机算法，将最坏情形时间上界中指数的主项从 $n$ 降至 **$0.776n$**。下表中 $n$ 是格的秩，两行均省略输入比特长度的多项式因子。

| 一般情形下的精确欧氏 CVP | 时间复杂度上界 |
| --- | --- |
| [Aggarwal、Dadush 和 Stephens-Davidowitz，FOCS 2015，推论 6.5](https://arxiv.org/pdf/1504.01995v2#page=21) | $2^{n+o(n)}$ |
| **本工作** | **$2^{0.776n+o(n)}$** |

设输入总比特长度为 $ℓ$，计入预处理后，论文给出的最坏情形时间和比特空间上界均为 $2^{0.776n+o(n)}\\mathrm{poly}(ℓ)$。算法对每个合法输入的成功概率至少为 90%。

## 比较范围

这里允许任意有理目标向量，格点的系数可以取任意整数。[Abboud 和 Kumar](https://arxiv.org/abs/2501.03688) 研究了系数限于 0 和 1 的特殊情形，[Hhan 的定理 5.1](https://arxiv.org/pdf/2609.02764#page=37) 则要求目标到格的距离满足额外上界。首页采用与本工作适用范围一致的结果作比较。

## 数值验证

下载并解压本页的结果包，在脚本所在目录使用 Python 3.10 或更高版本运行以下命令。

\`\`\`bash
python3 Verify_CVP_0776.py
python3 Verify_CVP_0776.py --geometry
\`\`\`

第一条命令核对表 1、相关标量不等式和附录 A.4 的素数计数。第二条还检查几何界所需的有限不等式。脚本不执行 CVP 搜索，论文中的解析证明仍需数学审阅。`,

    en: `## Running time

Given a lattice and a target, exact Euclidean CVP asks for a lattice point at minimum Euclidean distance from the target. Returning any one of the closest points suffices.

The classical randomized algorithm in [Theorem 1.1](Exact_CVP_0776.pdf) reduces the leading term in the worst-case time exponent from $n$ to **$0.776n$**. Here $n$ is the lattice rank. Both entries omit factors polynomial in the input bit length.

| Unrestricted exact Euclidean CVP | Time upper bound |
| --- | --- |
| [Aggarwal, Dadush and Stephens-Davidowitz, FOCS 2015, Corollary 6.5](https://arxiv.org/pdf/1504.01995v2#page=21) | $2^{n+o(n)}$ |
| **This work** | **$2^{0.776n+o(n)}$** |

For inputs of total bit length $ℓ$, the paper bounds both worst-case time and bit space by $2^{0.776n+o(n)}\\mathrm{poly}(ℓ)$ including preprocessing. The success probability is at least 90% on every valid input.

## Scope of comparison

The target may be any rational vector, and the lattice coefficients range over all integers. [Abboud and Kumar](https://arxiv.org/abs/2501.03688) study a special case with binary coefficients. [Theorem 5.1 of Hhan](https://arxiv.org/pdf/2609.02764#page=37) requires an additional bound on the distance to the lattice. The comparison above uses the unrestricted problem.

## Numerical verification

Extract the result package and run the following commands in the script directory with Python 3.10 or later.

\`\`\`bash
python3 Verify_CVP_0776.py
python3 Verify_CVP_0776.py --geometry
\`\`\`

The first command checks Table 1, the subsidiary scalar inequalities and the prime counts in Appendix A.4. The second also checks finite inequalities underlying the geometric bounds. The script performs no CVP search. The analytical arguments require separate mathematical review.`,
  },
};
