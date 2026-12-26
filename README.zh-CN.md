**[项目网站](https://sduciphermind.github.io/CiphermindCryptanalysis/?lang=zh)** · **[English README](README.md)**

# <picture><source media="(prefers-color-scheme: dark)" srcset="docs/ciphermind-mark-on-dark.png"><img src="docs/ciphermind-mark.png" alt="" width="36" height="36"></picture> CipherMind Lab

**AI for Crypto**

## 仓库结构

| 目录 | 研究材料 |
| :--- | :--- |
| [HashCollision](HashCollision/) · 哈希函数 | [RIPEMD](HashCollision/ripemd/) · [SHA-2](HashCollision/sha2/) · [SHA-3](HashCollision/sha3/) · [AES-192-DM](HashCollision/aes-192-dm/) · [Ascon](HashCollision/ascon/) · [Monolith-64](HashCollision/monolith/) · [Tip4](HashCollision/tip4/) |
| [BlockCipher](BlockCipher/) · 分组密码 | [全轮 PRESENT-128 和 PRESENT-80 密钥恢复](BlockCipher/2026-3128.pdf) |
| [PQC](PQC/) · 后量子密码 | [精确欧氏 CVP](PQC/exact-euclidean-cvp/) · [UOV](PQC/uov-ip-f4/) |
| [MathTheory](MathTheory/) · 数学理论 | [倾斜映射下的同维代数逼近问题](MathTheory/Hexagon-Tilting-Chi-Zhang.pdf) · [三维卡拉比-丘簇的权重单值猜想](MathTheory/CY3-Weight-Monodromy.pdf) · [Lean 4 材料](MathTheory/) |

[网站源码](docs/) · [验证结果](#验证结果)

---

## 后量子密码

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [精确欧氏最近向量问题（CVP）](PQC/exact-euclidean-cvp/) | [时间复杂度 2<sup>n+o(n)</sup>](https://arxiv.org/pdf/1504.01995v2#page=21) | 降至 2<sup>0.776n+o(n)</sup> |
| [UOV（uov-Ip）F4 矩阵复杂度估计](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=uov-ip-f4&lang=zh) | [直接 PWXL 约 2<sup>146</sup> 门等价](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) | 降低 9.95 比特 |

CVP 的两项时间上界均省略输入比特长度的多项式因子，n 表示格的秩。[论文（PDF）](PQC/exact-euclidean-cvp/Exact_CVP_0776.pdf) · [数值验证](PQC/exact-euclidean-cvp/#numerical-verification)

在论文的结构假设下，F4 矩阵计算预计需要 2<sup>136.05</sup> 门等价。该数值是 RAM 模型下的估计。 [论文（PDF）](PQC/uov-ip-f4/sources/paper/main.pdf) · [原始结果包（ZIP）](PQC/uov-Ip_f4mq_release.zip)

---

<a id="目标算法与结果"></a>

## 哈希函数安全性分析

### 全轮碰撞

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [全 64 步 RIPEMD-128 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-sfs&lang=zh) | [54 步实际碰撞](https://doi.org/10.46586/tosc.v2025.i2.16-33) | 增加 10 步 |

### 缩减轮实际碰撞

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [首次 58 步 RIPEMD-160 实际自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd160-58s-fs&lang=zh) | [42 步实际半自由起始碰撞](https://eprint.iacr.org/2025/1531) | 增加 16 步 |
| [44轮SHA-256实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha256-44r-sfs&lang=zh) | [同期 44/45 轮实际半自由起始碰撞（清华大学于红波老师团队 / Wishful Cryptanalysis）](https://github.com/DayanCryptoLab/WishfulCryptanalysis) | 独立 QUAD-106 路线（较本团队 43 轮增加 1 轮） |
| [首次 43 轮 SHA-256 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha256-43r-sfs&lang=zh) | [39 轮实际半自由起始碰撞](https://doi.org/10.1007/978-3-031-58716-0_6) | 增加 4 轮 |
| [首次 40 轮 SHA-512 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha512-40r-sfs&lang=zh) | [39 轮实际半自由起始碰撞](https://doi.org/10.1007/978-3-662-48800-3_25) | 增加 1 轮 |
| [首次 4 轮 SHA3-384 实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-384-4r&lang=zh) | [3 轮实际碰撞](https://doi.org/10.1007/978-3-662-43933-3_12) | 增加 1 轮 |
| [首次 8 轮 AES-192-DM 实际固定 IV 碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=aes-192-dm-8r-fixed-iv&lang=zh) | [7 轮实际固定 IV 碰撞](https://eprint.iacr.org/2026/1050) | 增加 1 轮 |
| [首次 6 轮 Ascon-Hash256 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ascon-hash256-6r-sfs&lang=zh) | [4 轮实际半自由起始碰撞](https://doi.org/10.46586/tosc.v2025.i3.577-632) | 增加 2 轮 |
| [首次 3 轮 Monolith-64 压缩函数实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=monolith64-3r-comp&lang=zh) | [2 轮理论碰撞](https://doi.org/10.46586/tosc.v2025.i3.337-367) | 增加 1 轮 |
| [首次 3 轮 Tip4 定长与变长模式实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=tip4-3r-official-modes&lang=zh) | [3 轮定长模式实际近碰撞](https://doi.org/10.46586/tosc.v2024.i4.97-137) | 首次3轮完整碰撞 |

### 理论碰撞攻击

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [全 64 步 RIPEMD-128 标准 IV 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-std-iv&lang=zh) | [54 步实际碰撞](https://doi.org/10.46586/tosc.v2025.i2.16-33) | 增加 10 步（理论） |
| [6 轮 SHAKE128 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=shake128-6r&lang=zh) | [6 轮理论复杂度 2<sup>121</sup>](https://eprint.iacr.org/2026/2107) | 降低 41.3 比特 |
| [6 轮 SHA3-224 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-224-6r&lang=zh) | [5 轮实际碰撞](https://doi.org/10.1007/s00145-019-09313-3) | 增加 1 轮（理论） |
| [6 轮 SHA3-256 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-256-6r&lang=zh) | [5 轮实际碰撞](https://doi.org/10.1007/s00145-019-09313-3) | 增加 1 轮（理论） |

---

## 分组密码安全性分析

[全轮 PRESENT 密钥恢复论文（PDF）](BlockCipher/2026-3128.pdf) · [IACR ePrint 2026/3128](https://eprint.iacr.org/2026/3128)

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [全轮（31 轮）PRESENT-128 密钥恢复](BlockCipher/) | [30 轮](https://doi.org/10.46586/tosc.v2026.i1.318-344) | 增加 1 轮 |
| [全轮（31 轮）PRESENT-80 密钥恢复](BlockCipher/) | [29 轮](https://doi.org/10.1109/TIT.2024.3474701) | 增加 2 轮 |

---

## 数学理论研究

| 研究问题 | 已有结果 | 本项进展 |
| :--- | :--- | :--- |
| [倾斜映射下的同维代数逼近问题](MathTheory/Hexagon-Tilting-Chi-Zhang.pdf) | [局部逼近成立](https://arxiv.org/pdf/1303.5948#page=9) | [提出全局情形的候选反例（Lean 4 证明代码）](MathTheory/Tilting-Obstruction-Lean.zip) |
| [三维卡拉比-丘代数簇的权重单值猜想的证明](MathTheory/CY3-Weight-Monodromy.pdf) | [特定严格半稳定三维簇情形成立](https://doi.org/10.1155/S1073792804130250) | [提出 p>5 情形的证明（Lean 4 形式化材料）](MathTheory/CY3-Weight-Monodromy-Lean-Materials.zip) |

倾斜映射草稿讨论 Scholze 综述中的猜想 2.15，尚未经同行评审。Lean 4 压缩包已加入所提供的 `paths-delta.txt`，原有形式化结果仍带有前提。CY3 草稿也尚未经同行评审，其一般性结论引用外部结果 [SR26] 和 [OAI26]。所提供的 ZIP 包含 Lean 声明清单，并非可独立编译的完整工程；详见 [MathTheory](MathTheory/)。

---

## 验证结果

UOV 结果包有单独的校验程序。使用 Python 3.10 或更高版本运行 `python3 -X utf8 -B PQC/uov-ip-f4/verify/verify_all.py`，可核对论文数据、算术关系和文件完整性。

- [全 64 步 RIPEMD-128 标准初始值理论碰撞攻击（ZIP）](docs/reports/ripemd128-64s-std-iv/RIPEMD128_Full64_StdIV_PublicClaim_20261216.zip) · 脚本核对参考实现，并将 6 个复杂度估计值与生日界比较。包内未提供标准初始值下的实际碰撞对。
- [下载 58 步 RIPEMD-160 结果包（ZIP）](docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip)
- [44 轮 SHA-256 报告（PDF）](docs/reports/sha256-44r-sfs/aimind_44r_sha256_sfs.pdf) · [结果包（ZIP）](docs/reports/sha256-44r-sfs/aimind_44r_sha256_sfs.zip)
- [43 轮 SHA-256 报告（PDF）](docs/reports/sha256-43r-sfs/aimind_43r_sha256_sfs.pdf) · [结果包（ZIP）](docs/reports/sha256-43r-sfs/aimind_43r_sha256_sfs.zip)
- [40 轮 SHA-512 半自由起始与严格 512 比特自由起始碰撞结果包（ZIP）](docs/reports/sha512-40r-sfs/aimind_40r_sha512_sfs.zip)
- [8 轮 AES-192-DM 固定 IV 碰撞结果包（ZIP）](docs/reports/aes-192-dm-8r-fixed-iv/aes_192_dm_practical_collision.zip)
- [首次 3 轮 Monolith-64 压缩函数实际碰撞 (ZIP)](docs/reports/monolith64-3r-comp/monolith64-3r-comp.zip)
- [首次 3 轮 Monolith-64 海绵模式实际半自由起始碰撞 (ZIP)](docs/reports/monolith64-3r-sponge-sfs/monolith64-3r-sponge-sfs.zip)
- [首次 3 轮 Tip4 定长与变长模式实际碰撞 (ZIP)](docs/reports/tip4-3r-official-modes/tip4-3r-official-modes.zip)

在仓库根目录使用 Python 3.8 或更高版本运行哈希验证和网站路径检查，仅依赖标准库。

```bash
python3 -B verify_all.py
```

也可按算法分别验证。详见[英文验证说明](README.md#verify-the-results)。

```bash
# SHA-2（43 轮与 44 轮 SHA-256 半自由起始碰撞；40 轮 SHA-512 半自由起始与严格 512 比特自由起始碰撞）
python3 -B HashCollision/sha2/verify_results.py

# AES-192-DM（7 组 7 轮和 8 轮实际固定 IV 碰撞）
python3 -B HashCollision/aes-192-dm/verification/verify_collisions.py --markdown HashCollision/aes-192-dm/abstract_7r_8r_aes_192_dm_practical_collision.md

# SHA-3（4 轮 SHA3-384；6 轮 SHAKE128 理论碰撞攻击早停幸存对；历史 SHA3-224 实验的见证消息）
python3 -B HashCollision/sha3/verify_results.py

# ASCON（5 轮和 6 轮 Ascon-Hash256 半自由起始碰撞）
python3 -B HashCollision/ascon/verify_results.py

# RIPEMD（RIPEMD-128 半自由起始碰撞对、标准初始值参考检查和 RIPEMD-160 自由起始碰撞对）
python3 -B HashCollision/ripemd/verify_results.py

# Monolith-64 & Tip4
python3 -B HashCollision/monolith/monolith64-3r-comp/verification/verify_collisions.py --markdown HashCollision/monolith/monolith64-3r-comp/abstract_3r_monolith64_compression_practical_collision.md
python3 -B HashCollision/monolith/monolith64-3r-sponge-sfs/verification/verify_collisions.py --markdown HashCollision/monolith/monolith64-3r-sponge-sfs/abstract_3r_monolith64_sponge_sfs_practical_collision.md
python3 -B HashCollision/tip4/tip4-3r-official-modes/verification/verify_collisions.py --markdown HashCollision/tip4/tip4-3r-official-modes/abstract_3r_tip4_official_modes_practical_collision.md
```

历史 SHA3-224 实验的完整 8 项检查（复杂度模型、连接器与查找表）还需要 `numpy`。

```bash
python3 -B HashCollision/sha3/sha3-224-6r/verify/verify_all.py
```
