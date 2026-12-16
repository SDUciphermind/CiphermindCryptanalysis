# Results Comparison for 6-Round NIST FIPS 202 SHA3-224 Collision Attacks

All entries below target **6-round NIST FIPS 202 SHA3-224** ($r_{\mathrm{rate}}=1152$, $c=448$, full $d=224$-bit output, standard round constants $RC_0,\dots,RC_5$, standard all-zero capacity initial value $IV=0^{448}$, single-block message with `01 || pad10*1` padding) in the **classical** computation model. One time unit equals one 6-round `Keccak-f[1600]` evaluation.

## 1. Classical Single-Block Full-Collision Comparison Across Five Accounting Models

We keep the three reference baselines strictly separated:
1. **Generic classical birthday bound** on $d=224$-bit digests: $2^{112.00}$ at $1-e^{-1/2}\approx 39.35\%$ success and $2^{112.50}$ at $1-e^{-1}\approx 63.21\%$ success.
2. **Prior Period-32 single-block baseline**: Period-32 characteristic ($k_1=276, k_2=146, k_3=19, k_4=4, k_5=26, d_5=24, m_{\mathrm{AE}}=141.40$) with deterministic 2-round extended-matrix elimination leaving $k_3=19$ round-2 conditions to probabilistic forward filtering ($2^{107.36}$ under bitwise-operation Model A at $L_2=1$; $2^{108.57}$ under single-core CPU Model B at $L_2=2$).
3. **Unpublished single-block benchmark**: Period-32 characteristic ($k_2=99, k_3=7, k_4=4, k_5=26$, collision subset $s=2^{145.61}$) evaluated under the nominal formula $k_3+k_4+(k_5+\log_2 s)/2 = 96.805 \approx 2^{96.81}$ at $39.35\%$ success ($2^{97.31}$ time and $2^{86.31}$ table entries at $63.21\%$ success).

| Accounting model / formula | Success prob. | Generic birthday | Prior Period-32 baseline | Unpublished benchmark | **This work (all-shell $-0.47\text{b}$ / $\mathrm{wt}\le 7$ LB $-0.46\text{b}$)** | Change vs. $2^{96.81}$ |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| **1. Nominal SOTA-0 formula** ($k_{3,\mathrm{rem}}+k_4+(k_5+m_{\mathrm{AE}})/2$, unprojected $k_5=26$) | $39.35\%$ | $2^{112.00}$ | $2^{106.70}$ ($L_2=0$) | $2^{96.81}$ | **$2^{87.70}$** / **$2^{87.70}$** | **$-9.10$ bits** |
| **2. `[ZHL24]`-exact formula** [[ZHL24]](../abstract_sha3_224_6r_full_collision.md#ref-zhl24) ($d_5=24$, exact $2^{24}$ $m_{\mathrm{AE}}$) | $39.35\%$ | $2^{112.00}$ | $2^{105.70}$ ($L_2=0$) | $2^{96.81}$ | **$2^{86.23}$** / **$2^{86.24}$** ($2^{86.70}$ no-cross) | **$-10.58$ bits** |
| **3. Model C (strict zero-early-abort)** ($1.0$ full 6r eval per $\alpha_3$-message) | $63.21\%$ | $2^{112.50}$ | $2^{107.20}$ ($L_2=1$) | $2^{97.31}$ | **$2^{86.73}$** / **$2^{86.74}$** ($2^{87.20}$ no-cross) | **$-10.08$ bits** ($-10.58\text{b}$ matched) |
| **4. All-step Model A** [[GLST22]](../abstract_sha3_224_6r_full_collision.md#ref-glst22) ($56{,}064$ bit-ops = 1 eval; $163.31$ evals/hit) | $63.21\%$ / $39.35\%$ | $2^{112.50}$ / $2^{112.00}$ | $2^{107.36}$ | $2^{97.31}$ / $2^{96.81}$ | **$2^{94.09}$** / **$2^{94.10}$** ($2^{93.59}$ at $39.35\%$) | **$-2.72$ bits** ($-3.22\text{b}$ at $39.35\%$) |
| **5. All-step single-core CPU Model B** (strict all-in, $915.35$ evals/hit) | $63.21\%$ / $39.35\%$ | $2^{112.50}$ / $2^{112.00}$ | $2^{108.57}$ | $2^{97.31}$ / $2^{96.81}$ | **$2^{96.57}$** / **$2^{96.58}$** ($2^{96.07}$ at $39.35\%$) | **$-0.24$ bits** ($-0.74\text{b}$ at $39.35\%$) |
| *5b. Single-core CPU Model B (core Schur + FES + S2, $852.79$ evals/hit)* | $63.21\%$ | $2^{112.50}$ | $2^{108.57}$ | $2^{97.31}$ | **$2^{96.47}$** / **$2^{96.48}$** | **$-0.34$ bits** |
| *5c. Single-core CPU Model B (fastest SOA 6r reference $1.346\text{M/s}$, $968.70$ evals/hit)* | $63.21\%$ | $2^{112.50}$ | $2^{108.57}$ | $2^{97.31}$ | **$2^{96.65}$** / **$2^{96.66}$** | **$-0.16$ bits** |
| **Flat-table storage $M$** (entries / 48-byte aligned records) | $63.21\%$ | $2^{112.50}$ | $2^{83.20}$ ($2^{88.79}\text{ B}$) | $2^{86.31}$ ($2^{91.89}\text{ B}$) | **$2^{82.73}$** (**$2^{88.31}\text{ B}$**) | **$-3.58$ bits** vs. $2^{86.31}$ |

## 2. Related Literature in Distinct Settings (Not Directly Comparable)

| Work and venue | Rounds | Setting and target | Reported complexity | Comparability note |
| --- | :---: | --- | --- | --- |
| Guo et al. [[GLL+20]](../abstract_sha3_224_6r_full_collision.md#ref-gll20) (*J. Cryptol.* 2020) | 5-round SHA3-224 | Classical full collision ($d=224$) | Practical (3-round connector) | Fewer rounds (5-round vs. 6-round) |
| Guo, Liu, Song, and Tu [[GLST22]](../abstract_sha3_224_6r_full_collision.md#ref-glst22) (ASIACRYPT 2022) | 6-round SHA3-224 | **Quantum** full collision ($d=224$, $O(1)$ qRAM) | $2^{97.75}/\sqrt{S}$ quantum ($2^{193}$ classical) | Quantum setting; classical cost exceeds $2^{112}$ |
| Zhang, Hou, and Liu [[ZHL24]](../abstract_sha3_224_6r_full_collision.md#ref-zhl24) (CRYPTO 2024) | 5-round SHA3-224 | Classical 2-block internal-differential collision | $2^{96.67}$ | Fewer rounds and 2-block absorption ($M_0 \Vert M_1$) |

## 3. Secondary GPU Roof-Line Calibration Note

On an NVIDIA GeForce RTX 3060 Ti (`CUDA_VISIBLE_DEVICES=0`), register-resident 6-round `Keccak-f[1600]` executes completely in registers with zero global memory traffic at $4.076 \times 10^9$ evaluations/s, whereas an earlier unsplit GPU solver (`v5.0`, scanning $6.47 \times 10^9$ round-2 candidates to emit $12{,}230$ verified $\alpha_3$-hits in $201.98\text{ ms}$, or $60{,}549.9$ hits/s) streams syndrome and lookup tables through device memory. That $\approx 48{:}1$ register-ALU versus VRAM-lookup roof-line asymmetry yields $2^{94.71}$ in bitwise-operation Model A ($252.37$ evals/hit) and $2^{102.77}$ in same-GPU wall-clock ratio ($67{,}309.49$ GPU-evals/hit). On a matched single CPU core (`OMP_NUM_THREADS=1`), both the `v6.0` 6-bit pure-$B_1$ split solver and the vectorized `uint64` 6-round Keccak benchmark ($1.272\times 10^6$ evals/s; independent AOS/SOA cross-checks $1.234\times 10^6$–$1.346\times 10^6$ evals/s) operate out of cache under identical vector widths, yielding $915.35$ 6-round equivalents per $\alpha_3$-hit ($2^{96.57} < 2^{96.81}$).
