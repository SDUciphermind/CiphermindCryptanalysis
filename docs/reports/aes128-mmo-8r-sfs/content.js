window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["aes128-mmo-8r-sfs"] = {
  source: "aes128-mmo-8r-sfs(1).zip",
  markdown: {
    zh: `## 8 轮半自由起始碰撞

在 AES-128 的 Matyas–Meyer–Oseas（MMO）压缩函数中，半自由起始模型允许选择一个链接值，两条不同的单块消息共用该值。目标是经过 8 轮后，全部 128 个输出比特相同。估计时间为 **$2^{61.99}$ 次等价的 8 轮压缩函数调用**，表存储为 **64 KiB**。

## 与此前结果的比较

| 研究 | 轮数 | 估计工作量 | 工作量单位 |
| --- | ---: | ---: | --- |
| Dong 等，2022 | 8 | $2^{72}$ | 起点计算 |
| 本工作 | 8 | $2^{61.99}$ | 等价的 8 轮压缩函数调用 |

两项研究的轮数相同。首页标注的“降低 10.01 比特”采用交付报告的折算，即把此前的一次起点计算计作一次压缩函数调用。该数值是折算后的估计，两篇报告使用的原始计量单位不同。[Dong 等，Triangulating Rebound Attack on AES-like Hashing](https://eprint.iacr.org/2022/731)

## 实验记录

交付样本中，两条消息的 16 个输出字节有 8 个相同，即 64 比特部分匹配。另一次实验观察到最多 96 比特的部分匹配。此前 Dong 等人实际实现了 6 轮结果。本工作的完整 128 比特、8 轮碰撞仍属于理论预测。`,
    en: `## 8-round semi-free-start collision

In the AES-128 Matyas–Meyer–Oseas (MMO) compression function, a semi-free-start collision lets the two distinct one-block messages share one chosen chaining value. The target is equality of all 128 output bits after 8 rounds. The estimated cost is **$2^{61.99}$ equivalent 8-round compression calls** with **64 KiB** of table storage.

## Comparison with previous work

| Study | Rounds | Estimated work | Unit |
| --- | ---: | ---: | --- |
| Dong et al., 2022 | 8 | $2^{72}$ | Starting-point computations |
| This work | 8 | $2^{61.99}$ | Equivalent 8-round compression calls |

Both studies reach 8 rounds. The 10.01-bit reduction shown on the results page assumes one starting-point computation in the earlier paper costs one compression call. The papers give estimates in different units. [Dong et al., Triangulating Rebound Attack on AES-like Hashing](https://eprint.iacr.org/2022/731)

## Experimental evidence

In the supplied sample, 8 of 16 output bytes agree, a 64-bit partial match. A separate experiment observed partial matches of up to 96 bits. Dong et al. implemented a 6-round example. For the complete 128-bit output at 8 rounds, the evidence supports a theoretical estimate.`,
  },
};
