# Theoretical Matrix Bounds

Square homogeneous quadrics; polynomial factors in $m$ are suppressed. Costs are field operations of the form $2^{cm}$ at $\omega=2.81$. MS denotes the Moreno--Socias almost-revlex hypothesis. The new generic square results are in characteristic zero.

| Analysis | Peak rows / columns | MS / supplied trace | Exponent $c$ |
| --- | --- | --- | ---: |
| Macaulay | $4^m$ / $4^m$ | No / No | 5.6200 |
| Kouba--Neiger--Safey El Din, Theorem 1.1 | $(3\sqrt3/2)^m$ / $4^m$ | Yes / Yes | 3.7829 |
| KNS finite sum, refined analysis | $(3\sqrt3/2)^m$ / $4^m$ | Yes / Yes | 3.5649 |
| This work: Lefschetz | $(3\sqrt3/2)^m$ / $(3\sqrt3/2)^m$ | No / No | 3.5649 |
| This work: reachability | $2^m$ / $2^m$ | Yes / No | 2.8100 |

The Lefschetz exponent is $\omega+\log_2(27/16)$. Under the almost-revlex hypothesis, reachability gives exponent $\omega$ while counting zero reductions and starting without a supplied trace. Our finite-sum analysis refines the exponent obtained from the KNS bound.

## Explicit coarse peak bounds

The square rows apply to generic systems in characteristic zero with $m\ge5$. The overdetermined row assumes the almost-revlex and truncated Hilbert-profile conditions, with $m\ge2$ and $m<s\le m(m+1)/2$.

| System | Peak columns $W$ | Peak rows $R$ |
| --- | --- | --- |
| Square homogeneous | $2^m/32\le W\le256m2^m$ | $2^m/(4m^{3/2})\le R\le512m^{3/2}2^m$ |
| Square affine | $\sqrt m\,2^m/32\le W\le256m^{3/2}2^m$ | $2^m/(4m^{3/2})\le R\le512m^{3/2}2^m$ |
| Overdetermined homogeneous | $P/m\le W\le m^3P$ | $P/m\le R\le2m^3P$ |

$$
P=\max_t[z^t]\big[(1-z)^{s-m}(1+z)^s\big]_+.
$$

The bracket denotes truncation at the first nonpositive coefficient. These are dimension bounds in the prescribed F4 model. The finite-parameter estimator uses finer degree-wise counts, not merely these relaxed constants.

Source: [Introduction, Tables 1 and 2](../sources/paper/01_introduction.tex); [comparison derivations](../sources/paper/app_comparisons.tex).
