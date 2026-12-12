# First Practical Free-Start Collision Attack on 58-Step RIPEMD-160

## Abstract

<!-- abstract:start -->
We present the first practical free-start collision attack on 58-step RIPEMD-160 ($72.5\%$ of the full 80-step compression function, starting from step 1), extending practical step-1 collision cryptanalysis by 16 steps beyond the 42-step semi-free-start and standard-IV records of Zhang et al. [[ZLW+25]](#ref-zlw25) (ASIACRYPT 2025) and Lu et al. [[LYL+26]](#ref-lyl26) (ePrint 2026/1744), and by 14 steps beyond the 44-step step-1 theoretical semi-free-start limit ($2^{76.9}$ [[ZLW+25]](#ref-zlw25)). We formulate a unified constraint-solving, multi-path differential clustering, and twisted feed-forward convolution framework: a single-word message difference $\Delta m_{13} = +2^{16}$ is paired with a sparse 4-word chaining-value difference $\Delta CV$ to induce a 25-step zero-difference middle zone in both branches ($\Delta X_{14..43} = 0$, $\Delta Y_{17..46} = 0$), while four twisted feed-forward tail-convolution modes cancel against $\Delta CV$ modulo $2^{32}$ ($p_{\mathrm{tail}} = 2^{-44.50}$). Coupling SMT-based prefix construction with multi-path differential clustering, structured Stage-2 message modification ($m_{15}$-outer / $m_{12}$-inner loop inversion, $p_{\mathrm{FULL}} = 2^{-10.09}$), and lossless single-step $Y_{15}$ locked-bit early-abort filtering reduces expected work under middle-tail independence to $2^{49.09}$ equivalent 58-step compressions ($2^{50.02}$ with exact 16-bit half-word MitM and no early abort; $2^{51.66}$ conservative without early abort) with negligible memory ($< 1.1\text{ MiB}$). Executing the attack yields a verified 58-step colliding pair $(CV_1, M_1) \ne (CV_2, M_2)$.
<!-- abstract:end -->

---

## Results Overview

All attacks below target the standard ISO/IEC 10118-3 RIPEMD-160 [[DBP96]](#ref-dbp96) compression function $C_r(CV, M)$ with full 160-bit output and standard 5-word feed-forward. Following Zhang et al. [[ZLW+25]](#ref-zlw25), time complexity $T_{\mathrm{eq}}$ is measured in equivalent $r$-step compressions ($2r$ single-branch step evaluations per compression, charging both halves of each pair and 100% of setup phases). Full model comparisons and step-by-step cost derivations appear in [results_comparison.md](tables/results_comparison.md) and [complexity_breakdown.md](tables/complexity_breakdown.md).

| Work and attack model | Steps ($\%$ of 80) | Total work ($T_{\mathrm{eq}}$) | Practical result / status |
| :--- | :---: | :---: | :--- |
| Li et al. [[LLW23]](#ref-llw23) (ToSC 2023 / FSE 2024, Step-1 SFS) | 41 / 42 / 43 | $2^{59.7}$ / $2^{67.3}$ / $2^{74.8}$ | Theoretical |
| Zhang et al. [[ZLW+25]](#ref-zlw25) (ASIACRYPT 2025, Step-1 SFS) | 41 / 42 | $2^{49.8}$ / $2^{53.9}$ | Practical (41- and 42-step pairs) |
| Zhang et al. [[ZLW+25]](#ref-zlw25) (ASIACRYPT 2025, Step-1 SFS) | 43 / 44 | $2^{62.3}$ / $2^{76.9}$ | Theoretical (previous step-1 record) |
| Zhang et al. [[ZLW+25]](#ref-zlw25) (ASIACRYPT 2025, Middle-start SFS) | 48 (middle) | $2^{74.6}$ ($2^{64}$ mem) | Theoretical (starts mid-compression) |
| Lu et al. [[LYL+26]](#ref-lyl26) (ePrint 2026/1744, Std-IV 2-block) | 42 (52.5%) | $2^{47.4}$ | Practical (3 pairs, 560 cores) |
| **This work** (Step-1 Free-Start, $\Delta m_{13}=+2^{16}$, $<1.1\text{ MiB}$) | **58 (72.5%)** | **$2^{49.09}$** ($2^{50.02}$ MitM / $2^{51.66}$ no-EA) | **Practical verified pair** |

---

## Representative Verified 58-Step Free-Start Collision Pair

Below is the verified 58-step (`72.5%` of full RIPEMD-160, starting from step 1) free-start colliding compression-function input pair $(CV_1, M_1) \ne (CV_2, M_2)$ satisfying $CV_1 \ne CV_2$ and $M_1 \ne M_2$, with $\Delta m_{13} = +2^{16}$ (`0x00010000`) and $\Delta CV = (\texttt{ffffffb8}, \texttt{fdfffffe}, \texttt{fffffffc}, \texttt{00000000}, \texttt{fffffffc}) \pmod{2^{32}}$. All values are standard 32-bit unsigned integer hex words in word order $(h_0, \dots, h_4)$ and $(m_0, \dots, m_{15})$ (ISO/IEC 10118-3, no message padding at the compression-function interface); little-endian 20-byte digest serialization is also shown.

**Chaining Values $CV_1, CV_2$ (5 × 32-bit words, 160 bits each)**
```text
CV1 = 198587ec 2b4100b3 0dd6301d e3db930a beff25dc
CV2 = 198587a4 294100b1 0dd63019 e3db930a beff25d8
```

**Message Block $M_1$ (16 × 32-bit words, 512 bits)**
```text
5147e486 7b86e2e1 a6a9ba11 93e084c4 65c5bd78 d2207027 dac7688b 238d7a54
7e0f907b 03dd8afb e9716333 9069831f d380c88b ed7efd2a 0c0562c1 93e0db79
```

**Message Block $M_2$ (16 × 32-bit words, 512 bits; differs only at $m_{13}$)**
```text
5147e486 7b86e2e1 a6a9ba11 93e084c4 65c5bd78 d2207027 dac7688b 238d7a54
7e0f907b 03dd8afb e9716333 9069831f d380c88b ed7ffd2a 0c0562c1 93e0db79
```

**Common 58-Step Compression Output $C_{58}(CV_1, M_1) = C_{58}(CV_2, M_2)$ (160 bits)**
```text
H (uint32 words) = 10f7c603 87f27148 50b7ebe3 bb14cde1 7fbfe442
H (LE 20 bytes)  = 03c6f7104871f287e3ebb750e1cd14bb42e4bf7f
```

**Standalone Verification (Python 3, standard library only)**
```bash
python verification/verify_58step_collision.py
```

---

## Attack Geometry

![Double-branch m[13] free-start collision attack geometry on 58-step RIPEMD-160](figures/ripemd160_58step_fs_geometry.png)

*Figure 1: Double-branch attack geometry for the 58-step RIPEMD-160 free-start collision from step 1. Green regions denote Stage-1 (12 fixed message words and $\Delta CV$) and Stage-2 ($\{m_8, m_{10}, m_{12}, m_{15}\}$, with $m_{15}$ outer / $m_{12}$ inner loop inversion) controlled message modification; yellow regions denote the uncontrolled closure cluster ($p_{\mathrm{FULL}} = 2^{-10.09}$ with $M_1$-first $Y_{15}$ 1-step locked-bit early abort) and re-activated 58-step tails ($L[44..57]$, $R[47..57]$, 4-pair twisted-FF convolution $p_{\mathrm{tail}} = 2^{-44.50}$) whose modular differences cancel against $\Delta CV$ into $\Delta H = 0^{160}$. Editable source: [ripemd160_58step_fs_geometry.tex](figures/ripemd160_58step_fs_geometry.tex) ([PDF](figures/ripemd160_58step_fs_geometry.pdf)).*

---

## Companion Tables

- [Literature comparison across RIPEMD-160 collision models](tables/results_comparison.md)
- [Step-by-step complexity decomposition and feed-forward verification](tables/complexity_breakdown.md)

---

## References

- <a id="ref-dbp96"></a>**[DBP96]** H. Dobbertin, A. Bosselaers, and B. Preneel. *RIPEMD-160: A Strengthened Version of RIPEMD*. Fast Software Encryption (FSE 1996), LNCS 1039, pp. 71–82, Springer (1996). [DOI](https://doi.org/10.1007/3-540-60865-6_44).
- <a id="ref-mps13"></a>**[MPS+13]** F. Mendel, T. Peyrin, M. Schläffer, L. Wang, and S. Wu. *Improved Cryptanalysis of Reduced RIPEMD-160*. ASIACRYPT 2013, LNCS 8270, pp. 484–503, Springer (2013). [DOI](https://doi.org/10.1007/978-3-642-42045-0_25).
- <a id="ref-wsl17"></a>**[WSL17]** G. Wang, Y. Shen, and F. Liu. *Cryptanalysis of 48-step RIPEMD-160*. IACR Transactions on Symmetric Cryptology 2017(2), pp. 177–202 (2017). [DOI](https://doi.org/10.13154/tosc.v2017.i2.177-202).
- <a id="ref-lmw17"></a>**[LMW17]** F. Liu, F. Mendel, and G. Wang. *Collisions and Semi-Free-Start Collisions for Round-Reduced RIPEMD-160*. ASIACRYPT 2017, LNCS 10624, pp. 158–186, Springer (2017). [DOI](https://doi.org/10.1007/978-3-319-70694-8_6).
- <a id="ref-ldm19a"></a>**[LDM+19a]** F. Liu, C. Dobraunig, F. Mendel, T. Isobe, G. Wang, and Z. Cao. *Efficient Collision Attack Frameworks for RIPEMD-160*. CRYPTO 2019, LNCS 11693, pp. 117–149, Springer (2019). [DOI](https://doi.org/10.1007/978-3-030-26951-7_5).
- <a id="ref-ldm19b"></a>**[LDM+19b]** F. Liu, C. Dobraunig, F. Mendel, T. Isobe, G. Wang, and Z. Cao. *New Semi-Free-Start Collision Attack Framework for Reduced RIPEMD-160*. FSE 2020; IACR Transactions on Symmetric Cryptology 2019(3), pp. 169–192 (2019). [DOI](https://doi.org/10.13154/tosc.v2019.i3.169-192).
- <a id="ref-lws23"></a>**[LWS+23]** F. Liu, G. Wang, S. Sarkar, R. Anand, W. Meier, Y. Li, and T. Isobe. *Analysis of RIPEMD-160: New Collision Attacks and Finding Characteristics with MILP*. EUROCRYPT 2023, LNCS 14007, pp. 189–219, Springer (2023). [DOI](https://doi.org/10.1007/978-3-031-30634-1_7).
- <a id="ref-llw23"></a>**[LLW23]** Y. Li, F. Liu, and G. Wang. *Automating Collision Attacks on RIPEMD-160*. FSE 2024; IACR Transactions on Symmetric Cryptology 2023(4), pp. 112–142 (2023); ePrint 2024/350. [DOI](https://doi.org/10.46586/tosc.v2023.i4.112-142) · [ePrint](https://eprint.iacr.org/2024/350).
- <a id="ref-zlw25"></a>**[ZLW+25]** Z. Zhang, M. Li, H. Wang, S. Hou, W. Wang, and M. Wang. *Improved Semi-Free-Start Collision Attacks on RIPEMD-160*. ASIACRYPT 2025, LNCS, pp. 221–252, Springer (2026); full version ePrint 2025/1531. [DOI](https://doi.org/10.1007/978-981-95-5018-0_8) · [ePrint](https://eprint.iacr.org/2025/1531).
- <a id="ref-lyl26"></a>**[LYL+26]** Z. Lu, H. Yu, Y. Li, X. Zhang, and X. Lin. *Improved Collision Attack on RIPEMD-160*. IACR Cryptology ePrint Archive 2026/1744 (2026). [ePrint](https://eprint.iacr.org/2026/1744).
