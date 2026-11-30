**[项目网站](https://sduciphermind.github.io/CiphermindCryptanalysis/?lang=zh)** · **[English README](README.md)**

# CiphermindCryptanalysis

**AI-Assisted Cryptanalysis of Hash Functions（面向哈希函数的 AI 辅助密码分析）**

**CipherMind**

面向 **SHA-3** 与 **ASCON** 的 AI 辅助实际密码分析结果归档仓库，收录各结果的完整说明文档、技术路线图、分析表格与纯 Python 标准库独立验证脚本。

[网站源码](docs/) · [仓库结构](#仓库结构) · [目标算法与结果](#目标算法与结果) · [验证结果](#验证结果)

---

## 仓库结构

```text
CiphermindCryptanalysis/
├── docs/                                         # 项目静态网站源码
├── sha3/                                         # SHA-3 密码分析结果与独立验证脚本
│   ├── README.md
│   ├── verify_results.py
│   ├── sha3-384-4r/                              # 4 轮 SHA3-384 首次实际碰撞资料包
│   │   ├── abstract_4r_sha3_384_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}、trail_comparison.*
│   │   ├── tables/                               # 结果对比、复杂度、总耗时、实验与路径表
│   │   ├── references/                           # 基线文献与状态数据
│   │   └── verification/                         # verify_collisions.py 与 collisions.json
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
└── verify_all.py                                 # 仓库根目录统一验证入口
```

---

## 目标算法与结果

| 算法 | 结果 | 攻击模型 | 核心指标 | 完整报告 | 技术路线 | 验证脚本 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SHA-3** | **4 轮 SHA3-384** | 经典固定 IV 碰撞（两块填充，完整 384 比特摘要） | 约 2³⁹·⁹ 次置换等价（1660 比特 13.50 s）；207 字节 4 对耗时 20.29 s | [报告](sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md) | [technical_route.png](sha3/sha3-384-4r/figures/technical_route.png) | [verify_collisions.py](sha3/sha3-384-4r/verification/verify_collisions.py) |
| **SHA-3** | **6 轮 SHAKE128 理论碰撞攻击** | 经典碰撞，复杂度估计（单块 1338 比特，完整 256 比特摘要） | 2⁷⁹·⁷⁰ 次 6 轮计算（此前 2¹²¹ [TSGWGX26]、2¹²³·⁵ [GLST22]）；不假设早停为 2⁸⁰·⁹²；墙钟校准 2⁸⁴·²⁰–2⁸⁴·⁵³；未给出完整碰撞，仅提供早停幸存对 | [报告](sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md) | [technical_route.svg](sha3/shake128-6r/figures/technical_route.svg) | [verify_survivor_pair.py](sha3/shake128-6r/verification/verify_survivor_pair.py) |
| **ASCON** | **6 轮 Ascon-Hash256（SFS）** | 半自由起始碰撞（NIST `p[6]` 与前缀 6 轮，完整 256 比特摘要） | 6 组碰撞见证（含 2 个 15 字节形式，共 8 种消息）；约 2⁴³·¹⁵ 次 `p[6]` 等价（基线 2⁴⁵·³⁰）；2 卡 480.49 s 获 3 组新碰撞 | [报告](ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/6r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5 轮 Ascon-Hash256（SFS）** | 半自由起始碰撞（两块 64 比特，完整 256 比特摘要） | 7 组完整碰撞（单卡 RTX PRO 6000 耗时 1.2 s / 14.6 s）；静态 GAD 2⁸⁵ → 2⁶⁹ | [报告](ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5 轮 Ascon-Hash256（FS）** | 自由起始碰撞（完整 256 比特摘要） | 名义复杂度 2²²（原最佳 2⁴¹）；0.181 s 获 20 对，共 37 组不同碰撞对 | [报告](ascon/5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-fs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-fs/verification/verify_collisions.py) |

---

## 验证结果

在仓库根目录使用 Python 3.8+ 运行（仅依赖标准库）：

```bash
python3 -B verify_all.py
```

或按算法分别验证（英文说明见 [`README.md#verify-the-results`](README.md#verify-the-results)）：

```bash
# SHA-3（4 轮 SHA3-384；6 轮 SHAKE128 理论碰撞攻击早停幸存对）
python3 -B sha3/verify_results.py

# ASCON（6 轮 Ascon-Hash256 SFS；5 轮 SFS 与 FS）
python3 -B ascon/verify_results.py
```
