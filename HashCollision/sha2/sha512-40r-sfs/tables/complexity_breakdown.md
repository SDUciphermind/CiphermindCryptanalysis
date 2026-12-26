# Table 2. Construction and computational cost

[Main report](../abstract_40r_sha512_sfs_practical_collision.md) · [Experimental validation](experimental_validation.md) · [Round-by-round trail](trail_comparison.md)

## 1. Key technical improvements

1. **Bidirectional 256-state bit-parallel `BMI2` waterfall (`SFS-COLL`, 40 rounds).**
   - *Prior bottleneck*: Full DAG backward waterfalls required $4\text{ MiB}$ per-thread tables and capped leaf extraction, leaving 40-round `SFS-COLL` at $2^{58.23}\,\mathrm{CF}_{40}$.
   - *New mechanism*: Hardware `BMI2` `_pext_u64`/`_pdep_u64` partitions all 56 non-wrap bit layers of the 8-stage backward waterfall into compact bitmask transitions with AVX2 `hist[0..56]` buffers and sparse backward `_pdep_u64` reachability pruning along recorded edges, eliminating $>97\%$ of false-positive wrap seeds and streaming leaves inline with zero heap allocation in $256\text{--}512\text{ KiB}$ of RAM.
   - *Resource change*: Pinning $(S_{16}, W_{16})$ fixes $S_{17}$ with probability 1 ($\operatorname{wt}(S_{16}\oplus S'_{16}) = 29$) and yields a rear differential cost of $D_{\mathrm{rear}} = 27.9943$ bits (plus 3.0000 bits for the $\sigma_1(W_{25})$ sign filter), slashing expected work by 16.64 bits to $E[T] = 2^{41.10}\,\mathrm{CF}_{40}$ ($T_{\sqrt{2}} = 2^{41.60}\,\mathrm{CF}_{40}$) and enabling a practical 16-thread CPU solve in 11,477.93 s.

2. **Shifted $m = 1$ waterfall with 64-bit `Ch` annihilation and 2-bit NAF feed-forward (`FS-COLL`, 40 rounds).**
   - *Prior bottleneck*: Closing all 8 output words of 512-bit Davies--Meyer feed-forward with a generic active final word incurs high carry-extension cost at the final round.
   - *New mechanism*: Shifting pivots to $\{15:2^{63}, 24:2^{63}\}$ yields a 14-word zero plateau $W_{25}\dots W_{38}$ and an active exit word $\Delta_+ W_{39} = \sigma_0(W'_{24}) - \sigma_0(W_{24})$ that collapses to a 2-bit non-adjacent form ($\pm 2^{62} \pm 2^{55}$) under an exact rank-6 linear sign filter (6.00 bits), cancelling $\Delta_+ CV_0 = \Delta_+ CV_4 = -\Delta_+ W_{39} \pmod{2^{64}}$ while $\Delta CV_{1..3,5..7} = 0$. Enforcing exact 64-bit $E_{16} = E_{17}$ annihilates the round-17 `Ch` difference and reduces out-of-sample rear cost across $2^{28}$ fresh i.i.d. trials to $D_{\mathrm{rear,cond}} = 20.0516$ bits.
   - *Resource change*: Cuts 40-round strict 512-bit `FS-COLL` by 15.56 bits to $E[T] = 2^{39.22}\,\mathrm{CF}_{40}$ ($T_{\sqrt{2}} = 2^{39.72}\,\mathrm{CF}_{40}$, $256\text{ KiB}$ RAM), solving in 31.10 s on 16 CPU threads.

## 2. Stage-by-stage complexity breakdown

All $\mathrm{CF}_{40}$ conversions below charge the measured 16-thread 4-way AVX2 full 40-round compression throughput of $215.02\text{ M }\mathrm{CF}_{40}/\text{s}$ (`live AVX2` ruler); conservative figures against $350\text{ M }\mathrm{CF}_{40}/\text{s}$ are given in the notes and equations below.

| Stage / ID | Scope | Expected trials / calls | Cost per unit ($\mathrm{CF}_{40}$) | Time contribution ($\mathrm{CF}_{40}$) | Live memory | Conditions / source |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `SFS40-0`: Pinned rear core synthesis | Once (preprocessing) | 1 core ($\operatorname{wt}(S_{16}) = 29$) | $< 2^{30}$ | $\ll 2^{31}$ | $< 1\text{ MiB}$ | Fixed $(S_{16}, W_{16})$ fixing $S_{17}$ |
| `SFS40-1`: 8-stage `PEXT`/`PDEP` waterfall | Per candidate leaf | $2^{30.9943}$ leaves ($2.14\times 10^9$) | $2^{10.1024}$ ($195.6\text{k leaves/s}$) | $2^{41.0967}$ | $256\text{--}512\text{ KiB}$ | Uncapped 256-state bitmask DP |
| `SFS40-2`: $W_{17}$ & $\sigma_1(W_{25})$ sign filter | Online per leaf | $2^{30.9943} \to 2^{24.9949} \to 2^{21.9949}$ | Included in leaf loop | Included above | Register-resident | $5.9994\text{ b}$ (`w17`) + $3.0000\text{ b}$ (`ds1`) |
| `SFS40-3`: Rear propagation ($r=17\dots 25$) | Per `w17+ds1` survivor | $2^{21.9949}$ survivors | Early-abort $\le 9/40\ \mathrm{CF}_{40}$ | $< 2^{20}$ | Register-resident | $8.9836\text{ b}$ (`W18`) + $13.0019\text{ b}$ (`W19..25`) |
| `SFS40-4`: Full 40-round verification | On hit | 2 compressions | $1.0\ \mathrm{CF}_{40}$ | $2.0$ | $< 1\text{ KiB}$ | Exact 512-bit $\mathrm{CF}_{40}$ check |
| **`SFS40` Total ($E[T]$ / $T_{\sqrt{2}}$)** | **40-round `SFS-COLL`** | **$2^{30.9943}$ leaves** | **$c_{\mathrm{leaf}} = 2^{10.1024}$** | **$2^{41.10}$ / $2^{41.60}$** | **$256\text{--}512\text{ KiB}$** | **1 pair solved in 11,477.93 s (93.85% of $E[W_{17}]$)** |
| `FS40-1`: Shift-$m=1$ `PEXT` waterfall + core | Per candidate leaf | $2^{26.0516}$ leaves ($69.55\text{M}$) | $2^{13.1730}$ ($23.28\text{k leaves/s}$) | $2^{39.2246}$ | $256\text{ KiB}$ | $E_{16}=E_{17}$; rank-6 sign ($6.00\text{ b}$) + $20.0516\text{ b}$ MC |
| **`FS40` Total ($E[T]$ / $T_{\sqrt{2}}$)** | **40-round `FS-COLL`** | **$2^{26.0516}$ leaves** | **$c_{\mathrm{leaf}} = 2^{13.1730}$** | **$2^{39.22}$ / $2^{39.72}$** | **$256\text{ KiB}$** | **1 pair solved in 31.10 s (832,980 leaves)** |

## 3. Exact unsimplified complexity equations

Let $R_{\mathrm{CF}} = 215{,}018{,}400\ \mathrm{CF}_{40}/\text{s}$ denote the measured 16-thread 4-way AVX2 compression throughput (and $R_{\mathrm{cons}} = 350{,}000{,}000\ \mathrm{CF}_{40}/\text{s}$ the conservative hardware reference). With calibrated uncapped streaming rate $r_{\mathrm{SFS}} = 195{,}596.12\text{ leaves/s}$, independent rear difficulty $D_{\mathrm{rear,SFS}} = 27.9943$ bits, and exact 3-bit $\sigma_1(W_{25})$ sign filter:

$$
c_{\mathrm{leaf,SFS}} = \frac{R_{\mathrm{CF}}}{r_{\mathrm{SFS}}} = 2^{10.1024}\ \mathrm{CF}_{40}, \qquad E[T_{\mathrm{SFS,40}}] = c_{\mathrm{leaf,SFS}} \cdot 2^{D_{\mathrm{rear,SFS}} + 3.0} = 2^{41.0967}\ \mathrm{CF}_{40},
$$

$$
T_{\mathrm{SFS,40}}(\sqrt{2}) = \sqrt{2} \cdot E[T_{\mathrm{SFS,40}}] = 2^{41.5967}\ \mathrm{CF}_{40} \qquad (\text{conservative } 350\text{ M/s: } E[T]=2^{41.80},\ T_{\sqrt{2}}=2^{42.30}).
$$

For the companion 40-round strict 512-bit `FS-COLL` attack, with sustained rate $r_{\mathrm{FS}} = 23{,}282.0\text{ leaves/s}$, rank-6 sign filter ($6.0000$ bits), and out-of-sample $2^{28}$-trial rear difficulty $D_{\mathrm{rear,FS}} = 20.0516$ bits:

$$
c_{\mathrm{leaf,FS}} = \frac{R_{\mathrm{CF}}}{r_{\mathrm{FS}}} = 2^{13.1730}\ \mathrm{CF}_{40}, \qquad E[T_{\mathrm{FS,40}}] = c_{\mathrm{leaf,FS}} \cdot 2^{D_{\mathrm{rear,FS}} + 6.0} = 2^{39.2246}\ \mathrm{CF}_{40},
$$

$$
T_{\mathrm{FS,40}}(\sqrt{2}) = \sqrt{2} \cdot E[T_{\mathrm{FS,40}}] = 2^{39.7246}\ \mathrm{CF}_{40} \qquad (\text{conservative } 350\text{ M/s: } E[T]=2^{39.93},\ T_{\sqrt{2}}=2^{40.43}).
$$

In the live 40-round `SFS-COLL` capture run (`TurboBiDirPextSolver`, 16 threads), the solver ran at $152{,}863.56\text{ leaves/s}$ ($2{,}321.48\ W_{17}\text{-survivors/s}$) and found the complete 40-round collision at $31.09\text{M} / 33.13\text{M} = 93.85\%$ of the expected $W_{17}$-survivor count. Under the Poisson model, the $\sqrt{2}$ budget corresponds to $1 - e^{-\sqrt{2}} = 75.7\%$ capture probability.
