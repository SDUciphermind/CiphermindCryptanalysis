# Website Summary — Classical Collision Attack on Full 64-Step Standard-IV RIPEMD-128

## Table Entry
- **Target:** `RIPEMD-128 · Full 64-step standard-IV collision`
- **Message Length:** `256 bytes` (3 data blocks + 1 padding block) / `192 bytes` (2 data blocks + 1 padding block)
- **Time Complexity:** **$2^{61.51}$** (3 data blocks; $2^{61.52}$ with $M \le T$, $2^{61.70}$ in $64\text{ GB}$, $2^{62.09}$ in $1\text{ MB}$, $2^{62.48}$ in $< 10\text{ KB}$) / **$2^{61.85}$** (2 data blocks)
- **Model:** Full 64-step standard-IV hash function (theoretical collision attack, strictly below $2^{64}$)

---

## English Abstract

We present a classical theoretical collision attack on the **full 64-step standard-IV RIPEMD-128** hash function with standard Merkle–Damgård padding. Using equal-length 256-byte messages (three data blocks plus an identical padding block), the attack achieves an expected time complexity of **$2^{61.51}$** compression-function evaluations—and **$2^{61.52}$** when memory is bounded by time ($M \le T$)—improving upon the generic $2^{64}$ birthday bound by **$2.49$ bits**. Under tighter memory constraints, the complexity remains strictly below $2^{64}$, achieving **$2^{61.70}$** ($64\text{ GB}$), **$2^{62.09}$** ($1\text{ MB}$), and **$2^{62.48}$** ($< 10\text{ KB}$). A shorter 192-byte variant using two data blocks achieves **$2^{61.85}$**.

At a high level, the attack combines a multi-target first-block search from the fixed standard initial value with a multi-block differential cancellation cascade that drives the intermediate chaining difference to zero prior to identical padding. Complete technical details and artifacts will be published in our forthcoming paper.

---

## 中文摘要

我们提出了针对 **全轮 64 步标准初始值（Standard-IV）RIPEMD-128 哈希函数**（固定官方初始值、完整 Merkle–Damgård 填充、128 比特摘要）的经典理论碰撞攻击。在等长 256 字节消息（3 个数据块 + 1 个相同填充块）下，攻击的期望时间复杂度达到 **$2^{61.51}$** 次压缩函数运算（在内存不超过时间 $M \le T$ 的约束下为 **$2^{61.52}$**），较通用生日界 $2^{64}$ 降低 **$2.49$ 比特**；在受限内存条件下亦严格优于生日界，分别为 **$2^{61.70}$**（$64\text{ GB}$）、**$2^{62.09}$**（$1\text{ MB}$）与 **$2^{62.48}$**（$< 10\text{ KB}$）。采用 2 个数据块的 192 字节变体复杂度亦达到 **$2^{61.85}$**。

整体上，该攻击将固定标准初始值出发的多目标首块搜索与多块级联差分抵消相结合，在追加相同填充块之前将链值差分完全抵消为零。完整技术细节与证明材料将在后续论文中公开发布。
