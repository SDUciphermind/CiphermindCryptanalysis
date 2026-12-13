**[项目网站](https://sduciphermind.github.io/CiphermindCryptanalysis/?lang=zh)** · **[English README](README.md)**

# <picture><source media="(prefers-color-scheme: dark)" srcset="docs/ciphermind-mark-on-dark.png"><img src="docs/ciphermind-mark.png" alt="" width="36" height="36"></picture> CipherMind Lab

**AI for Crypto**

本仓库汇集 RIPEMD-128、RIPEMD-160、SHA-3、Ascon-Hash256、Monolith-64 与 Tip4 的碰撞研究结果。下表链接到每项结果的报告和此前最优工作的论文。

[目标算法与结果](#目标算法与结果) · [网站源码](docs/) · [仓库结构](#仓库结构) · [验证结果](#验证结果)

---

## 目标算法与结果

### 全轮碰撞

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [全 64 步 RIPEMD-128 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-sfs&lang=zh) | [54 步实际碰撞](https://doi.org/10.46586/tosc.v2025.i2.16-33) | 增加 10 步 |

### 缩减轮实际碰撞

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [首次 58 步 RIPEMD-160 实际自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd160-58s-fs&lang=zh) | [42 步实际半自由起始碰撞](https://eprint.iacr.org/2025/1531) | 增加 16 步 |
| [首次 4 轮 SHA3-384 实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-384-4r&lang=zh) | [3 轮实际碰撞](https://doi.org/10.1007/978-3-662-43933-3_12) | 增加 1 轮 |
| [首次 6 轮 Ascon-Hash256 实际半自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ascon-hash256-6r-sfs&lang=zh) | [4 轮实际半自由起始碰撞](https://doi.org/10.46586/tosc.v2025.i3.577-632) | 增加 2 轮 |
| [首次 5 轮 Ascon-Hash256 实际自由起始碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ascon-hash256-5r-fs&lang=zh) | [4 轮实际自由起始碰撞](https://doi.org/10.1186/s42400-024-00340-7) | 增加 1 轮 |
| [首次 3 轮 Monolith-64 压缩函数实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=monolith64-3r-comp&lang=zh) | [2 轮理论碰撞](https://doi.org/10.46586/tosc.v2025.i3.337-367) | 增加 1 轮 |
| [首次 3 轮 Tip4 定长与变长模式实际碰撞](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=tip4-3r-official-modes&lang=zh) | [3 轮定长模式实际近碰撞](https://doi.org/10.46586/tosc.v2024.i4.97-137) | 首次3轮完整碰撞 |

### 理论碰撞攻击

| 目标 | 此前最优（SOTA） | 改进内容 |
| :--- | :--- | :--- |
| [6 轮 SHAKE128 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=shake128-6r&lang=zh) | [6 轮理论复杂度 2<sup>121</sup>](https://eprint.iacr.org/2026/2107) | 降低 41.3 比特 |
| [6 轮 SHA3-224 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-224-6r&lang=zh) | [5 轮实际碰撞](https://doi.org/10.1007/s00145-019-09313-3) | 增加 1 轮（理论） |
| [6 轮 SHA3-256 理论碰撞攻击](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-256-6r&lang=zh) | [5 轮实际碰撞](https://doi.org/10.1007/s00145-019-09313-3) | 增加 1 轮（理论） |

---

## 仓库结构

```text
CiphermindCryptanalysis/
├── docs/                                         # 项目网站，reports/ 收录当前展示的报告
├── monolith/                                     # Monolith-64 压缩函数与海绵模式
│   ├── monolith64-3r-comp/
│   └── monolith64-3r-sponge-sfs/
├── tip4/                                         # Tip4 定长与变长模式
│   └── tip4-3r-official-modes/
├── sha3/                                         # SHA-3 密码分析结果与独立验证脚本
│   ├── README.md
│   ├── verify_results.py
│   ├── sha3-384-4r/                              # 4 轮 SHA3-384 首次实际碰撞资料包
│   │   ├── abstract_4r_sha3_384_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}、trail_comparison.*
│   │   ├── tables/                               # 结果对比、复杂度、总耗时、实验与路径表
│   │   ├── references/                           # 基线文献与状态数据
│   │   └── verification/                         # verify_collisions.py 与 collisions.json
│   ├── sha3-224-6r/                              # 历史 SHA3-224 实验，当前结果见上方报告
│   │   ├── abstract_sha3_224_6r_full_collision.md
│   │   ├── figures/                              # 攻击概览与连接器结构图 {png,pdf,svg,tex}
│   │   ├── tables/                               # 结果对比、复杂度分解与实验验证表
│   │   ├── data/ · oracle/ · src/                # 见证数据、参考实现与攻击源码
│   │   └── verify/                               # verify_witness.py 与 verify_all.py（8 项检查，需 numpy）
│   └── shake128-6r/                              # 6 轮 SHAKE128 理论碰撞攻击
│       ├── abstract_6r_shake128_d256_collision_cost.md
│       ├── figures/                              # technical_route.{svg,tex}
│       ├── tables/                               # 结果对比、复杂度分解与实验验证表
│       └── verification/                         # verify_survivor_pair.py 与 survivor_pair.json（早停幸存对，非碰撞）
├── ascon/                                        # ASCON 密码分析结果与独立验证脚本
│   ├── README.md
│   ├── verify_results.py
│   ├── 6r-ascon-hash256-sfs/                     # 6 轮 Ascon-Hash256 首次实际 SFS 碰撞资料包
│   │   ├── abstract_6r_ascon_hash256_sfs_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}
│   │   ├── tables/                               # 结果对比、复杂度、实验、路径、差分簇与 7 轮分析表
│   │   └── verification/                         # verify_collisions.py 与 6 组碰撞见证 JSON（8 种消息形式）
│   ├── 5r-ascon-hash256-sfs/                     # 5 轮 Ascon-Hash256 首次实际 SFS 碰撞资料包
│   │   ├── abstract_5r_ascon_hash256_sfs_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}
│   │   ├── tables/                               # 结果对比、复杂度、实验与路径表
│   │   └── verification/                         # verify_collisions.py 与 collisions.json（7 对）
│   └── 5r-ascon-hash256-fs/                      # 5 轮 Ascon-Hash256 首次实际 FS 碰撞资料包
│       ├── abstract_5r_ascon_hash256_fs_practical_collision.md
│       ├── figures/                              # technical_route.{png,pdf,tex}
│       ├── tables/                               # 结果对比、复杂度、实验与路径表
│       └── verification/                         # verify_collisions.py 与 fs_collisions.json（37 对）
├── ripemd/                                       # RIPEMD 密码分析结果与独立验证脚本
│   ├── README.md
│   ├── verify_results.py
│   ├── ripemd160-58s-fs/                         # RIPEMD-160 前 58 步的实际自由起始碰撞与验证程序
│   └── ripemd128-64s-sfs/                        # RIPEMD-128 完整 64 步的首个实际半自由起始碰撞资料包
│       ├── abstract_64step_ripemd128_sfs_practical_collision.md
│       ├── figures/                              # ripemd128_64step_sfs_geometry.{png,pdf,tex}
│       ├── tables/                               # 结果对比与复杂度分解表
│       └── verification/                         # verify_collisions.py、collisions.json（64 步与 60 步碰撞对）与 C 交叉验证
└── verify_all.py                                 # 仓库根目录统一验证入口
```

---

## 验证结果

- [下载 58 步 RIPEMD-160 结果包（ZIP）](docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip)
- [首次 3 轮 Monolith-64 压缩函数实际碰撞 (ZIP)](docs/reports/monolith64-3r-comp/monolith64-3r-comp.zip)
- [首次 3 轮 Monolith-64 海绵模式实际半自由起始碰撞 (ZIP)](docs/reports/monolith64-3r-sponge-sfs/monolith64-3r-sponge-sfs.zip)
- [首次 3 轮 Tip4 定长与变长模式实际碰撞 (ZIP)](docs/reports/tip4-3r-official-modes/tip4-3r-official-modes.zip)

在仓库根目录使用 Python 3.8+ 运行（仅依赖标准库）：

```bash
python3 -B verify_all.py
```

或按算法分别验证（英文说明见 [`README.md#verify-the-results`](README.md#verify-the-results)）：

```bash
# SHA-3（4 轮 SHA3-384；6 轮 SHAKE128 理论碰撞攻击早停幸存对；历史 SHA3-224 实验的见证消息）
python3 -B sha3/verify_results.py

# ASCON（6 轮 Ascon-Hash256 SFS；5 轮 SFS 与 FS）
python3 -B ascon/verify_results.py

# RIPEMD（RIPEMD-128 的 64 步和 60 步半自由起始碰撞，以及 RIPEMD-160 的 58 步自由起始碰撞）
python3 -B ripemd/verify_results.py

# Monolith-64 & Tip4
python3 -B monolith/monolith64-3r-comp/verification/verify_collisions.py --markdown monolith/monolith64-3r-comp/abstract_3r_monolith64_compression_practical_collision.md
python3 -B monolith/monolith64-3r-sponge-sfs/verification/verify_collisions.py --markdown monolith/monolith64-3r-sponge-sfs/abstract_3r_monolith64_sponge_sfs_practical_collision.md
python3 -B tip4/tip4-3r-official-modes/verification/verify_collisions.py --markdown tip4/tip4-3r-official-modes/abstract_3r_tip4_official_modes_practical_collision.md
```

历史 SHA3-224 实验的完整 8 项检查（复杂度模型、连接器与查找表）还需要 `numpy`：

```bash
python3 -B sha3/sha3-224-6r/verify/verify_all.py
```
