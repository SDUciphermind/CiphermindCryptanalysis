# First Practical Semi-Free-Start Collision on Full 64-Step RIPEMD-128

<!-- Abstract: 100–200 English words; actual count: 155 (excluding math and citation links; 174 whitespace-delimited tokens). -->

## Abstract

<!-- abstract:start -->
We present the first practical semi-free-start (SFS) collision on the full 64-step RIPEMD-128 compression function [[DBP96]](#ref-dbp96) with a common 128-bit chaining value, distinct 512-bit message blocks differing in a single bit ($\Delta M_{14} = 2^{31}$), and full 128-bit feed-forward. Building on the double-branch middle-start framework of Landelle and Peyrin [[LP13]](#ref-lp13) (EUROCRYPT 2013), we reduce the expected 64-step SFS complexity from $2^{61.88}$ to $2^{49.54}$ compression equivalents ($-12.34$ bits) and the 60-step complexity from $2^{57.88}$ to $2^{45.33}$ compression equivalents ($-12.55$ bits), under the independence assumption of the forward differential tails.

Our attack replaces the expensive starting-point setup of [[LP13]](#ref-lp13) with $O(1)$ multi-starting-point generation, aligns the left and right middle-round differential constraints on $M_1$, and accelerates the backward merge via dynamic-programming solvability filtering and message-word pre-filtering using $O(1)$ memory. We found a complete 64-step SFS colliding pair in $2.68$ hours on an 8-node CPU cluster (438 threads total; found on a 180-thread AMD EPYC 9684X node) and a 60-step SFS colliding pair in $43.3$ minutes on a 7-node AMD EPYC 7302 cluster (258 threads total).
<!-- abstract:end -->

## Results overview

All attacks target the standard RIPEMD-128 compression function (128-bit chaining value, 512-bit single-block message, 64 steps across 4 rounds per branch, standard constants, and full 128-bit modular feed-forward) [[DBP96]](#ref-dbp96). Total work is reported in calibrated full RIPEMD-128 compression equivalents (benchmarked against full 64-step compressions on the same CPU architecture, directly comparable to the calibrated $2^{61.88}$ and $2^{57.88}$ figures of [[LP13]](#ref-lp13)). All attacks require $O(1)$ memory ($256\text{ KiB}$ shared lookup table and $17.8\text{ KiB}$ working state per thread in our implementation). Free-start and fixed-IV collisions from [[MNS12]](#ref-mns12) and [[LYLY25]](#ref-lyly25) are included for context.

| Result / format | Total work (comp. eq.) | Complete instances / measured time |
| --- | ---: | --- |
| Mendel et al. [[MNS12]](#ref-mns12) (FSE 2012), 48-step free-start | $2^{40}$ | 1 practical free-start pair (distinct $CV$) |
| Lu et al. [[LYLY25]](#ref-lyly25) (ToSC 2025; FSE 2026), 54-step fixed-IV | $2^{54}$ | 1 practical fixed-IV pair |
| Landelle–Peyrin [[LP13]](#ref-lp13) (EUROCRYPT 2013), 60-step SFS | $2^{57.88}$ | Theoretical ($2^{46.72}$ starting-point setup) |
| Landelle–Peyrin [[LP13]](#ref-lp13) (EUROCRYPT 2013), 64-step SFS | $2^{61.88}$ | Theoretical ($2^{50.72}$ starting-point setup) |
| This work, 60-step SFS | **$2^{45.33}$** | **1 practical pair** ($43.3$ min, 7-node cluster, 258 threads) |
| This work, **full 64-step SFS** | **$2^{49.54}$** | **1 practical pair** ($2.68$ h, 8-node cluster, 438 threads) |

## A representative collision pair

The following complete single-block SFS collision pair satisfies $\mathrm{comp}_{64}(CV, M) = \mathrm{comp}_{64}(CV, M')$ under the exact full 64-step RIPEMD-128 compression function (steps $0$–$63$, standard constants $K_L, K_R$, standard permutations $R_L, R_R$, standard rotations $S_L, S_R$, and full 128-bit modular feed-forward) [[DBP96]](#ref-dbp96). All values are shown as 32-bit unsigned words in hexadecimal (standard RIPEMD-128 little-endian word convention); no padding is applied because the compression function operates directly on one 512-bit block. The two messages differ in a single bit, $M_{14} \oplus M'_{14} = \texttt{80000000}$. At step 64, the left branch terminates with modular difference $\Delta a_L = +\texttt{00000080}$ and the right branch with $\Delta b_R = -\texttt{00000080}$, which cancel identically in $h'_2 = h_3 + a_L + b_R \pmod{2^{32}}$.

**Common chaining value CV (4 words = 128 bits)**

```text
c5b7dfb6 a5170825 910dd236 8e9c7878
```

**Message M (16 words = 512 bits)**

```text
7882a67b e718d870 1547d40a 59d0a228 1c727034 287a156f f14c1070 3ac3328f
1f5ccc01 053cc262 df73de9b a2b44e5c 7140c502 b9581bbe e280174a 2d9c826c
```

**Message M' (16 words = 512 bits)**

```text
7882a67b e718d870 1547d40a 59d0a228 1c727034 287a156f f14c1070 3ac3328f
1f5ccc01 053cc262 df73de9b a2b44e5c 7140c502 b9581bbe 6280174a 2d9c826c
```

**Common 64-step compression output (4 words = 128 bits)**

```text
607d0bb7 a35291cf 76b021bd 40955e05
```

Whitespace only separates 32-bit hexadecimal words (equivalent little-endian byte digest: `b70b7d60cf9152a3bd21b076055e9540`).

[Verification program (Python)](verification/verify_collisions.py) · [Independent Dobbertin 1996 C verifier](verification/verify_dobbertin_1996_ref.c) · [Machine-readable pairs](verification/collisions.json)

```bash
python3 verification/verify_collisions.py --markdown abstract_64step_ripemd128_sfs_practical_collision.md
```

Requires only the Python 3 standard library. The script verifies all 8 official Dobbertin RIPEMD-128 test vectors, parses the displayed `CV`, `M`, `M'`, and digest directly from this Markdown file, checks $M \ne M'$, confirms exact 128-bit equality after all 64 steps plus feed-forward, and validates the 60-step witness in `verification/collisions.json`.

## Figures and tables

![Dual-branch semi-free-start collision attack geometry on full 64-step RIPEMD-128](figures/ripemd128_64step_sfs_geometry.png)

**Figure 1.** Dual-branch geometry of the $M_1$-free semi-free-start collision attack on full 64-step and 60-step RIPEMD-128 under $\Delta M_{14} = 2^{31}$, adapted from [[LP13]](#ref-lp13) with step indexing $0$–$63$ [[LYLY25]](#ref-lyly25). Green regions denote the probability-$1$ backward merge from $O(1)$ starting states (gray) at $(s_L=15, s_R=6)$ to a common 128-bit $CV$; yellow regions denote the $M_1$-aligned middle-round differential constraints ($p_{\mathrm{mid}} = 2^{-15.68}$), filtered forward differential tails ($L_{25..35}$, $R_{20..38}$), and Round-4 re-injection at $L_{60}$ ($+2^7$) and $R_{63}$ ($-2^7$) cancelling in feed-forward with probability $2^{-4.00}$.

- [Results comparison](tables/results_comparison.md)
- [Technical improvements, complexity breakdown, and cluster experiments](tables/complexity_breakdown.md)
- [Editable TikZ figure source](figures/ripemd128_64step_sfs_geometry.tex) · [Vector PDF](figures/ripemd128_64step_sfs_geometry.pdf)

## References

- <a id="ref-dbp96"></a>**[DBP96]** H. Dobbertin, A. Bosselaers, and B. Preneel. *RIPEMD-160: A Strengthened Version of RIPEMD*. FSE 1996, LNCS 1039, pp. 71–82, Springer, 1996. [DOI](https://doi.org/10.1007/3-540-60865-6_44).
- <a id="ref-lp13"></a>**[LP13]** F. Landelle and T. Peyrin. *Cryptanalysis of Full RIPEMD-128*. EUROCRYPT 2013, LNCS 7881, pp. 228–244, Springer, 2013 (journal version in *J. Cryptol.*, 2016). [DOI](https://doi.org/10.1007/978-3-642-38348-9_14) · [ePrint 2013/607](https://eprint.iacr.org/2013/607).
- <a id="ref-lyly25"></a>**[LYLY25]** Z. Lu, H. Yu, X. Lin, and S. Yuan. *Collision Attacks on Reduced RIPEMD-128*. IACR Transactions on Symmetric Cryptology (ToSC), 2025(2), pp. 16–33 (presented at FSE 2026). [DOI](https://doi.org/10.46586/tosc.v2025.i2.16-33) · [ePrint 2025/979](https://eprint.iacr.org/2025/979).
- <a id="ref-mns12"></a>**[MNS12]** F. Mendel, T. Nad, and M. Schläffer. *Collision Attacks on the Reduced Dual-Stream Hash Function RIPEMD-128*. FSE 2012, LNCS 7549, pp. 226–243, Springer, 2012. [DOI](https://doi.org/10.1007/978-3-642-34047-5_14).
- <a id="ref-wan14"></a>**[Wan14]** G. Wang. *Practical Collision Attack on 40-Step RIPEMD-128*. SAC 2014, LNCS 8781, pp. 444–460, Springer, 2014. [ePrint 2014/772](https://eprint.iacr.org/2014/772).
