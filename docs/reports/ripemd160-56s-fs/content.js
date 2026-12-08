window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["ripemd160-56s-fs"] = {
  source: "ripemd160_56step_fs_only_website_package.zip",
  markdown: {
    zh: `## 56 步实际自由起始碰撞

本工作给出 RIPEMD-160 压缩函数前 56 步的一对实际碰撞，覆盖全部 80 步的 70%。两组输入的初始链值不同，512 比特消息块也不同。完成第 56 步和前馈运算后，两者的全部 160 个输出比特相同。

## 与此前实际结果的比较

| 工作 | 碰撞模型 | 从第 1 步开始覆盖的步数 |
| --- | --- | ---: |
| [Zhang 等，ASIACRYPT 2025](https://eprint.iacr.org/2025/1531) | 半自由起始，两组输入共用可选的初始链值 | 42 |
| [Lu 等，ePrint 2026/1744](https://eprint.iacr.org/2026/1744) | 固定标准初始值 | 42 |
| 本工作 | 自由起始，两组输入使用不同的初始链值 | **56** |

首页的「增加 14 步」比较的是本工作的 56 步自由起始结果与 Zhang 等人的 42 步半自由起始结果，两项结果都给出了实际碰撞对。

## 实验记录

一台工作节点用 60 个 AVX2 线程，在 **3.92 分钟**内找到一对碰撞。实验记录给出的共同输出按小端字节序写为 \`e7d13891329dd05a0a74563ae983266ef6d88a28\`。

报告按中段和尾段相互独立的假设，估计期望工作量为 $2^{37.62}$ 次等效 56 步压缩计算，内存占用低于 3 MiB。`,
    en: `## Practical 56-step free-start collision

This work gives a collision pair for the first 56 steps of the RIPEMD-160 compression function, covering 70% of its 80 steps. The two inputs have different initial chaining values and different 512-bit message blocks. After step 56 and feed-forward, all 160 output bits agree.

## Comparison with previous practical results

| Work | Collision model | Steps covered from step 1 |
| --- | --- | ---: |
| [Zhang et al., ASIACRYPT 2025](https://eprint.iacr.org/2025/1531) | Semi-free-start, with a shared chosen initial chaining value | 42 |
| [Lu et al., ePrint 2026/1744](https://eprint.iacr.org/2026/1744) | Fixed standard initial value | 42 |
| This work | Free-start, with different initial chaining values | **56** |

The 14-step gain on the results page compares this 56-step free-start result with the 42-step semi-free-start result of Zhang et al. Both works give a practical collision pair.

## Experimental result

A single worker using 60 AVX2 threads found a collision pair in **3.92 minutes**. The common output in little-endian byte order is \`e7d13891329dd05a0a74563ae983266ef6d88a28\`.

Assuming independence between the middle and tail sections, the report estimates an expected cost of $2^{37.62}$ equivalent 56-step compressions. It reports memory use below 3 MiB.`,
  },
};
