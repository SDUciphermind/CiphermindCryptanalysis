window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["sha3-256-6r"] = {
  source: "sha3_256_6r_cui.zip",
  markdown: {
    zh: `## 完整碰撞

在标准全零初始值下，两条不同的 1084 比特单块消息经过 6 轮 SHA3-256，目标是全部 256 个摘要比特相同。按 39% 的成功率估算，所需工作量为 **$2^{109.43}$ 次 6 轮计算**。此前公开的实际完整碰撞达到 5 轮。[Guo 等，Journal of Cryptology](https://doi.org/10.1007/s00145-019-09313-3)

| 方法 | 成功率 | 6 轮计算次数 | 存储 |
| --- | ---: | ---: | --- |
| 本工作，完整碰撞 | 39% | $2^{109.43}$ | $2^{77.64}$ 条摘要记录 |
| 通用生日搜索 | 39% | $2^{128}$ | 可用低存储的循环检测 |

在相同成功率下，本工作的时间指数降低 18.57 比特。该估计假设后续轮的转移相互独立，且每个最终分组中的状态均匀分布。

## 近碰撞

若允许摘要在 6 个固定位置出现差异，估计工作量从 $2^{117.85}$ 降至 $2^{72.48}$，时间指数降低 45.37 比特。下表三项均采用与 Tu 等人相同的提前终止计费方式，存储均为常量。[Tu 等，IACR ePrint 2026/2107](https://eprint.iacr.org/2026/2107)

| 允许的摘要差异 | 本工作 | 此前同目标估计 |
| --- | ---: | ---: |
| 4 比特，固定位置 | $2^{104.03}$ | — |
| 5 比特，固定位置 | $2^{88.52}$ | — |
| 6 比特，固定位置 | $2^{72.48}$ | $2^{117.85}$ |

## 实验记录

在 21,890,228 条候选消息中，46 条通过了第 3 轮的内部条件，模型预期为 41.8 条。这项实验验证了中间条件的通过率，完整的 6 轮碰撞对仍属于理论预测。`,
    en: `## Full collision

The target is equality of all 256 digest bits for two distinct 1084-bit, single-block messages under the standard all-zero IV. At 39% success, the estimated cost is **$2^{109.43}$ evaluations of 6-round SHA3-256**. The previous practical full collision reached 5 rounds. [Guo et al., Journal of Cryptology](https://doi.org/10.1007/s00145-019-09313-3)

| Method | Success | 6-round evaluations | Storage |
| --- | ---: | ---: | --- |
| This work, full collision | 39% | $2^{109.43}$ | $2^{77.64}$ digest records |
| Generic birthday search | 39% | $2^{128}$ | Low memory with cycle finding |

At the same success probability, the time exponent falls by 18.57 bits. The estimate assumes independent later-round transitions and uniform states within each final group.

## Near-collisions

Allowing differences at six fixed digest positions reduces the estimated cost from $2^{117.85}$ to $2^{72.48}$, a reduction of 45.37 bits in the time exponent. All three estimates use constant memory and the early-abort accounting convention of Tu et al. [Tu et al., IACR ePrint 2026/2107](https://eprint.iacr.org/2026/2107)

| Allowed digest difference | This work | Prior estimate for the same target |
| --- | ---: | ---: |
| 4 bits, fixed positions | $2^{104.03}$ | — |
| 5 bits, fixed positions | $2^{88.52}$ | — |
| 6 bits, fixed positions | $2^{72.48}$ | $2^{117.85}$ |

## Experimental evidence

Of 21,890,228 candidate messages, 46 satisfied the third-round internal conditions, compared with 41.8 expected. The experiment measured the survival rate at this intermediate stage. The full 6-round collision remains a theoretical result.`,
  },
};
