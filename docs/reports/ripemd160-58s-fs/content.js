window.YISHAN_REPORT_CONTENT = window.YISHAN_REPORT_CONTENT || {};
window.YISHAN_REPORT_CONTENT["ripemd160-58s-fs"] = {
  source: "HashCollision/ripemd/ripemd160-58s-fs/abstract_58step_ripemd160_fs_practical_collision.md",
  markdown: {
    zh: `## 58 步实际自由起始碰撞

本工作给出 RIPEMD-160 压缩函数前 58 步的一对实际自由起始碰撞，覆盖全部 80 步的 72.5%。两组输入使用不同的初始链值和不同的 512 比特消息块。完成第 58 步及前馈运算后，两者的 160 比特输出完全相同。

## 与此前实际结果的比较

| 工作 | 碰撞模型 | 从第 1 步开始覆盖的步数 |
| --- | --- | ---: |
| [Zhang 等，ASIACRYPT 2025](https://eprint.iacr.org/2025/1531) | 半自由起始，两组输入共用可选的初始链值 | 42 |
| [Lu 等，ePrint 2026/1744](https://eprint.iacr.org/2026/1744) | 固定标准初始值 | 42 |
| 本工作 | 自由起始，两组输入使用不同的初始链值 | **58** |

首页的「增加 16 步」指本工作的 58 步自由起始碰撞与 Zhang 等人的 42 步半自由起始碰撞之间的步数差。两项工作均给出了实际碰撞对。

## 碰撞验证

结果包中的验证程序分别计算两组输入的 58 步压缩输出。两者的共同输出按小端字节序表示为 \`03c6f7104871f287e3ebb750e1cd14bb42e4bf7f\`。

在中段和尾段相互独立的假设下，报告估计找到一对碰撞的期望工作量为 $2^{49.09}$ 次等效 58 步压缩计算，所需内存低于 1.1 MiB。`,
    en: `## Practical 58-step free-start collision

This work gives a practical free-start collision for the first 58 steps of the RIPEMD-160 compression function, covering 72.5% of its 80 steps. The two inputs use different initial chaining values and different 512-bit message blocks. After step 58 and feed-forward, all 160 output bits agree.

## Comparison with previous practical results

| Work | Collision model | Steps covered from step 1 |
| --- | --- | ---: |
| [Zhang et al., ASIACRYPT 2025](https://eprint.iacr.org/2025/1531) | Semi-free-start, with a shared chosen initial chaining value | 42 |
| [Lu et al., ePrint 2026/1744](https://eprint.iacr.org/2026/1744) | Fixed standard initial value | 42 |
| This work | Free-start, with different initial chaining values | **58** |

The 16-step gain compares this 58-step free-start collision with the 42-step semi-free-start collision of Zhang et al. Both works give a practical collision pair.

## Collision verification

The verifier in the result package computes the 58-step compression output for each input. Their common output in little-endian byte order is \`03c6f7104871f287e3ebb750e1cd14bb42e4bf7f\`.

Assuming independence between the middle and tail sections, the report estimates an expected cost of $2^{49.09}$ equivalent 58-step compressions to find a pair, using less than 1.1 MiB of memory.`,
  },
};
