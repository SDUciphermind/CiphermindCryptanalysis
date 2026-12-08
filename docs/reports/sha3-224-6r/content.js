window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["sha3-224-6r"] = {
  source: "sha3_224_6r_cui.zip",
  markdown: {
    zh: `## 完整碰撞

在标准全零初始值下，两条不同的 143 字节单块消息经过 6 轮 SHA3-224，目标是全部 224 个摘要比特相同。按 63% 的成功率估算，所需工作量为 **$2^{108.57}$ 次 6 轮计算**。此前公开的实际完整碰撞达到 5 轮。[Guo 等，Journal of Cryptology](https://doi.org/10.1007/s00145-019-09313-3)

| 方法 | 成功率 | 6 轮计算次数 | 存储 |
| --- | ---: | ---: | --- |
| 本工作，完整碰撞 | 63% | $2^{108.57}$ | $2^{83.20}$ 条摘要记录 |
| 通用生日搜索 | 63% | $2^{112.50}$ | 可用低存储的循环检测 |

在相同成功率下，本工作的时间指数降低 3.93 比特。该估计假设后续轮的转移相互独立，且每个最终分组中的状态均匀分布。

## 近碰撞

下表比较允许少量摘要位不同的 6 轮理论结果。固定差异位置的三行使用 1148 比特单块消息，并沿用 Tu 等人的提前终止计费方式。[Tu 等，IACR ePrint 2026/2107](https://eprint.iacr.org/2026/2107)

| 允许的摘要差异 | 本工作 | 此前同目标估计 | 存储 |
| --- | ---: | ---: | --- |
| 1 比特，位置不限，143 字节消息 | $2^{106.05}$ | — | $2^{80.67}$ 条摘要记录 |
| 2 比特，固定位置 | $2^{67.34}$ | — | 常量 |
| 3 比特，固定位置 | $2^{66.34}$ | — | 常量 |
| 4 比特，固定位置 | $2^{66.34}$ | $2^{90.02}$ | 常量 |

## 实验记录

在扫描的 6.4 亿条候选消息中，31 条在前 4 轮符合预期的内部差分特征，模型预期为 22.1 条。交付包记录的是这项中间实验，完整的 6 轮碰撞对仍属于理论预测。`,
    en: `## Full collision

The target is equality of all 224 digest bits for two distinct 143-byte, single-block messages under the standard all-zero IV. At 63% success, the estimated cost is **$2^{108.57}$ evaluations of 6-round SHA3-224**. The previous practical full collision reached 5 rounds. [Guo et al., Journal of Cryptology](https://doi.org/10.1007/s00145-019-09313-3)

| Method | Success | 6-round evaluations | Storage |
| --- | ---: | ---: | --- |
| This work, full collision | 63% | $2^{108.57}$ | $2^{83.20}$ digest records |
| Generic birthday search | 63% | $2^{112.50}$ | Low memory with cycle finding |

At the same success probability, the time exponent falls by 3.93 bits. The estimate assumes independent later-round transitions and uniform states within each final group.

## Near-collisions

The following theoretical results allow a small difference in the 6-round digest. The three fixed-position rows use single-block 1148-bit messages and the early-abort accounting convention of Tu et al. [Tu et al., IACR ePrint 2026/2107](https://eprint.iacr.org/2026/2107)

| Allowed digest difference | This work | Prior estimate for the same target | Storage |
| --- | ---: | ---: | --- |
| 1 bit, any position, 143-byte messages | $2^{106.05}$ | — | $2^{80.67}$ digest records |
| 2 bits, fixed positions | $2^{67.34}$ | — | Constant |
| 3 bits, fixed positions | $2^{66.34}$ | — | Constant |
| 4 bits, fixed positions | $2^{66.34}$ | $2^{90.02}$ | Constant |

## Experimental evidence

Of 640 million candidate messages, 31 followed the predicted internal difference through 4 rounds, compared with 22.1 expected. The experiment validates an intermediate prediction. The full 6-round collision remains a theoretical result.`,
  },
};
