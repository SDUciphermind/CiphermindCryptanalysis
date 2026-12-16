# F4 Matrix Complexity for uov-Ip: Learning and Replay at $2^{136.05}$ Gate Equivalents

## Abstract

<!-- abstract:start -->
We refine F4 matrix-cost estimates for multivariate quadratic systems and apply them to uov-Ip, with 45 public quadratic equations in 119 variables over $\mathbb F_{256}$. Under regular quadratic highest parts, an almost-revlex initial ideal, and the square prefix profiles, homogeneous learning followed by affine replay reduces the estimated matrix work from $2^{133.46}$ to $2^{128.96}$ field operations at $\omega=2.81$, a reduction of approximately 4.50 bits. At 136 gate equivalents per field operation, the combined cost is $2^{136.05}$, 6.95 bits below the $2^{143}$-gate target. Peak coefficient storage decreases from $2^{96.57}$ to $2^{93.25}$ bits.

The analysis bounds columns introduced by symbolic preprocessing through standard divisors and monomial reachability, while charging selected rows and zero reductions. For generic square quadrics in characteristic zero, the matrix bound is $O^*(2^{(\omega+\log_2(27/16))m})$ without Moreno--Socias; under the almost-revlex hypothesis it becomes $O^*(2^{\omega m})$. Finite-field tests cover 1,024 systems per dimension from 3 through 10. On three planted 11-variable systems, learning and replay recovers the same reduced basis as direct F4 with a measured median-work ratio of 7.19.
<!-- abstract:end -->

## Results overview

The target is the classical algebraic analysis of UOV v3.0, parameter set uov-Ip, with 45 public quadrics in 119 variables over $\mathbb F_{256}$. The estimates use the square structural model and the reduction described below. [Paper](#ref-paper)

All work and storage values below are base-two logarithms. Work counts field operations at $\omega=2.81$; storage counts coefficient bits for one batch at a time, excluding trace indices and monomial tables.

| Route | Matrix work | Peak coefficient storage | Gain over direct affine F4 |
| --- | ---: | ---: | ---: |
| Direct affine F4 | 133.46 | 96.57 | Reference route |
| One guess, separate runs | 134.73 | 92.70 | Higher work; 256 generic-cost branches |
| **Homogeneous learning + affine replay** | **128.96** | **93.25** | **4.50 work bits; 3.32 storage bits** |

Learning and replay reduces matrix work by approximately $22.5\times$ and peak coefficient storage by approximately $10\times$. The peak holds $2^{90.25}$ bytes of coefficients.

The uniform conversion gives $2^{136.05}$ gate equivalents. Pricing multiplications and sparse updates separately gives $2^{134.81}$ modelled gates. These are alternative accounting conventions for the same matrix computation. The UOV specification lists direct PWXL at $2^{146}$ binary gates in the RAM model, already including the same 136-gate arithmetic factor. The F4 matrix estimate is 9.95 exponent bits lower in these gate units. [Cost details](tables/complexity_breakdown.md)

## Learning and replay mechanism

Starting from the 45 public quadratic equations in 119 variables, the Thomae--Wolf reduction eliminates one equation and restricts the remaining system to an affine slice, yielding 44 equations in 44 variables over $\mathbb F_{256}$ without outer guessing. Homogeneous learning and affine replay are then applied to this reduced square system.

![UOV square-core reduction and F4 trace reuse](figures/fig1_uov_f4_learning_replay.png)

**Figure 1.** A transverse slice supplies the square affine system. The homogeneous run learns independent rows and reducers; its recorded trace guides affine replay, including lower-degree tail reduction. Green marks the reduction and trace connection; yellow marks the learning and replay computations. [Editable TikZ](figures/fig1_uov_f4_learning_replay.tex) · [PDF](figures/fig1_uov_f4_learning_replay.pdf) · [SVG](figures/fig1_uov_f4_learning_replay.svg)

![Matrix work and storage comparison](figures/fig2_uov_matrix_resources.png)

**Figure 2.** Work and storage use separate axes and units. Values are rounded cost exponents at $\omega=2.81$; the one-guess route prices every assignment at the generic branch cost. [Plot source](src/plot_resources.py) · [PDF](figures/fig2_uov_matrix_resources.pdf) · [SVG](figures/fig2_uov_matrix_resources.svg)

## Supporting results

- [Technical report and assumptions](REPORT.md)
- [Asymptotic and peak-dimension bounds](tables/theoretical_bounds.md)
- [Stage-by-stage complexity and cost conversions](tables/complexity_breakdown.md)
- [All 16 round-three MQ parameter rows](tables/parameter_comparison.md)
- [Small-dimensional experiments and full-size extrapolation](tables/experimental_validation.md)
- [Machine-readable results](data/results.json) and [standalone consistency verifier](verify/verify_all.py)

## References

<a id="ref-paper"></a>**[Paper]** Haohai Suo, Guowei Liu, Shiyao Chen, and Meiqin Wang. *On the Complexity of the F4 Algorithm for MQ Systems*. [PDF](sources/paper/main.pdf) · [Introduction](sources/paper/01_introduction.tex) · [Applications](sources/paper/07_applications.tex) · [Bibliography](sources/paper/references.bib).

**[KNS]** Romain Kouba, Vincent Neiger, and Mohab Safey El Din. *A complexity analysis of the F4 Groebner basis algorithm with tracer data*. 2026 preprint.

**[ThomaeWolf]** Enrico Thomae and Christopher Wolf. *Solving Underdetermined Systems of Multivariate Quadratic Equations Revisited*. PKC 2012.

**[UOV]** The UOV team. *UOV: Unbalanced Oil and Vinegar. Specification Document*. Round 3, version 3.0, 2026. 
