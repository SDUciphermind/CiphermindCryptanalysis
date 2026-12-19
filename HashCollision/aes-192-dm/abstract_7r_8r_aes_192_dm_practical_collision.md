# Practical Fixed-IV Collisions on 7-Round and 8-Round AES-192-DM

## Abstract

<!-- abstract:start -->
We present the first practical fixed-IV collisions for 8-round AES-192 in Davies-Meyer hashing mode (AES-192-DM) and the first 2-block practical fixed-IV collisions for 7-round AES-192-DM. Previously, Tang et al. [[TQHD26]](#ref-tqhd26) at CRYPTO 2026 found a 3-block fixed-IV collision on 7-round AES-192-DM in $2^{54}$ compression evaluations (about one week on 80 NVIDIA A800 and 36 V100 GPUs), whereas Liu et al. [[LLH+26]](#ref-llh26) (IACR ePrint 2026/2965) reached 6-round 2-block fixed-IV collisions and Kölbl [[Kol26]](#ref-kol26) (IACR ePrint 2026/3009) gave a 1-block zero-IV 6-round collision in $2^{48.4}$ evaluations using $43.0\text{ GB}$ of memory. Under the independent-round differential transition and multi-trail disjointness model, our 2-block attacks cost $2^{30.64}$ 8-round evaluations and $2^{36.31}$ 7-round evaluations (a $17.69$-bit reduction on 7-round AES-192-DM while removing one block), requiring $0\text{ B}$ of algorithmic table storage.

Exploiting $w_0 = w_6 \oplus g(w_5)$, we release $\Delta w_0$ while keeping rounds 2 to 8 subkey differences and the round-2 inbound boundary $\Delta Y_2$ invariant, solving multi-trail inbound constraints in closed form without a prefix connector block. On a 64-thread Dual Intel Xeon Platinum 8558P server, we generated four 8-round collisions in $11.52\text{--}50.36\text{ s}$ ($0\text{ B}$ runtime table memory) and three 7-round collisions in $78.65\text{--}301.12\text{ s}$ ($4.375\text{ MiB}$ read-only lookup tables).
<!-- abstract:end -->

## Results overview

All rows below target classical fixed-IV full $128$-bit collisions on $r$-round AES-192-DM, $H_{t+1} = \mathrm{AES}_r(M_t, H_t) \oplus H_t$, where $\mathrm{AES}_r$ follows NIST FIPS 197 [[FIPS197]](#ref-fips197) with $192$-bit message blocks, $128$-bit chaining states, and final-round `MixColumns` omitted. Total work is reported in S-box-normalized equivalent $r$-round AES-192 evaluations ($112$, $132$, and $148$ S-boxes per block for $6$-round, $7$-round, and $8$-round AES-192, respectively).

| Result / format | Total work | Memory / storage | Complete instances / measured time |
| --- | ---: | --- | --- |
| Taiyama et al. [[TIM+24]](#ref-tim24) (ASIACRYPT 2024), 5-round, 1-block | $2^{61}$ | Not reported | Theoretical estimate only |
| Qin et al. [[QBD25]](#ref-qbd25) (CRYPTO 2025), 5-round, 1-block | $2^{21}$ | Negligible ($O(1)$ DDT table) | Practical (1 pair reported) |
| Kölbl [[Kol26]](#ref-kol26) (ePrint 2026/3009), 6-round, 1-block ($IV=0^{128}$) | $2^{48.4}$ | $37.2\text{ GB}$ tables ($43.0\text{ GB}$ peak host RAM) | 1 pair (wall-clock time not reported) |
| Liu et al. [[LLH+26]](#ref-llh26) (ePrint 2026/2965, `1C-15`/`1C-16`), 6-round, 2-block | Not reported | Not reported | 2 pairs ($25\text{ min}$ local run for `1C-15`) |
| Tang et al. [[TQHD26]](#ref-tqhd26) (CRYPTO 2026), 7-round, 3-block | $2^{54}$ | $2^{8}$ entries (DDT root table) | 1 pair; $\approx 1\text{ week}$ (80 A800 + 36 V100 GPUs) |
| This work, **7-round, 2-block** (and 4-block ASCII-prefixed) | **$2^{36.31}$** | **$0\text{ B}$ table** ($4.375\text{ MiB}$ read-only LUTs) | **3 pairs; $78.65\text{--}301.12\text{ s}$** (64-thread Xeon 8558P) |
| This work, **8-round, 2-block** (and 4-block ASCII-prefixed) | **$2^{30.64}$** | **$0\text{ B}$** | **4 pairs; $11.52\text{--}50.36\text{ s}$** (64-thread Xeon 8558P) |

## A representative collision pair

The pair below is an unpadded 2-block ($48$-byte, $384$-bit) full $128$-bit collision for 8-round AES-192-DM under the standard zero initial value $IV = H_0 = 0^{128}$ (instance `8r_aes192_dm_2block_zeroiv`, found in $11.52\text{ s}$ on 64 threads; the remaining six 7-round and 8-round colliding pairs on $IV = 0^{128}$, the SHA-256 initial state, and shared 48-byte ASCII prefixes are archived in [`verification/collisions.json`](verification/collisions.json)). Each line in $M$ and $M'$ represents one $24$-byte AES-192 key block mapped in standard FIPS-197 byte order (`w[0..5]`), and each $16$-byte chaining state uses column-major $4\times 4$ byte indexing (`4c + row`), running rounds 1 to 7 with `MixColumns` and round 8 without `MixColumns` under standard FIPS-197 round constants.

**Message M (48 bytes, two 24-byte blocks)**

```text
7839d5d94048b0d0 68c24624842e5056 488e34387e4d6891
c02737a8f6dcda39 cea9ddfaea5f7d07 1a535c3f40cc9c91
```

**Message M' (48 bytes, two 24-byte blocks)**

```text
7878d5b3685ca4f8 6ac24624842e5056 609a200456597cad
c22937ccdec8ce11 cca9ddfaea5f7d07 3247480368d888ad
```

**Common digest (16 bytes, 128 bits)**

```text
7fa8050bb6a6ec50 10f8c28ac7c2d52b
```

Whitespace only separates hexadecimal groups.

[Verification program](verification/verify_collisions.py) · [Machine-readable pairs](verification/collisions.json)

```bash
python3 verification/verify_collisions.py --markdown abstract_7r_8r_aes_192_dm_practical_collision.md
```

Requires only the Python 3.8+ standard library (`0` third-party packages). Running the command verifies the official NIST FIPS-197 Appendix B and Appendix C.1–C.3 test vectors, parses and recomputes the displayed 8-round pair ($M \ne M'$, $H(M) = H(M') = \mathtt{7fa8050bb6a6ec5010f8c28ac7c2d52b}$), and checks all 7 forged 7-round and 8-round fixed-IV collisions in `verification/collisions.json` along with negative controls.

## Figures and tables

![Technical route](figures/technical_route.png)

**Figure 1.** Two-block closed-form multi-trail rebound structure for 8-round (and 7-round) fixed-IV AES-192-DM, eliminating the prefix connector block required in the 3-block framework of Tang et al. [[TQHD26]](#ref-tqhd26). Green regions denote 3-round closed-form inbound connectors in which $w_0 = w_6 \oplus g(w_5)$ leaves $\Delta w_0$ unconstrained from the fixed initial state ($\Delta H_0 = 0$, gray) and at the active intermediate state $\Delta H_1$; yellow bands schematically regroup active byte supports across the outbound differential transitions to the zero-difference digest ($\Delta H_2 = 0^{128}$, white). Outbound probabilities $p_{\mathrm{out},1}$ and $p_{\mathrm{out},2}$ follow the AES DDT under the independent-round transition model.

- [Results comparison](tables/results_comparison.md)
- [Technical improvements and complexity breakdown](tables/complexity_breakdown.md)
- [Experimental validation and forged instances](tables/experimental_validation.md)
- [Parameterized multi-trail differential structure](tables/trail_comparison.md)

## References

- <a id="ref-fips197"></a>**[FIPS197]** National Institute of Standards and Technology. *Advanced Encryption Standard (AES)*. FIPS PUB 197 (November 2001; historical Appendix B and C test vectors) and FIPS PUB 197-upd1 (May 2023). [Official standard](https://doi.org/10.6028/NIST.FIPS.197-upd1).
- <a id="ref-kol26"></a>**[Kol26]** S. Kölbl. *Practical Fixed-Plaintext Key Collisions on Reduced-Round AES*. IACR Cryptology ePrint Archive, Paper 2026/3009, November 2026. [ePrint 2026/3009](https://eprint.iacr.org/2026/3009).
- <a id="ref-llh26"></a>**[LLH+26]** G. Liu, K. Jia, H. Yu, Z. Wang, T. Cong, J. Fan, A. Wang, and X. Wang. *Do Alice and Bob Dream of the Oracle? Wishful Cryptanalysis*. IACR Cryptology ePrint Archive, Paper 2026/2965 (arXiv:2611.27729), November 2026; companion archive `DayanCryptoLab/WishfulCryptanalysis` (`1C-15`, `1C-16`, `1D-7`). [ePrint 2026/2965](https://eprint.iacr.org/2026/2965).
- <a id="ref-qbd25"></a>**[QBD25]** L. Qin, W. Bi, and X. Dong. *Guess-and-Determine Rebound: Applications to Key Collisions on AES*. CRYPTO 2025, Part I, LNCS 16004, pp. 139–171, Springer, 2025. [ePrint 2025/486](https://eprint.iacr.org/2025/486).
- <a id="ref-tim24"></a>**[TIM+24]** K. Taiyama, K. Sakamoto, R. Ito, K. Taka, and T. Isobe. *Key Collisions on AES and Its Applications*. ASIACRYPT 2024; IACR Cryptology ePrint Archive, Paper 2024/1508, 2024. [ePrint 2024/1508](https://eprint.iacr.org/2024/1508).
- <a id="ref-tqhd26"></a>**[TQHD26]** L. Tang, L. Qin, S. Hou, and X. Dong. *Guess-and-Determine Rebound Revisited: Full Quantum Collision Attack on AES-256 in DM Hash Mode*. CRYPTO 2026, Part V, LNCS 16804, pp. 435–467, Springer, 2026; IACR Cryptology ePrint Archive, Paper 2026/1050. [ePrint 2026/1050](https://eprint.iacr.org/2026/1050).
