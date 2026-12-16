# Stage-by-Stage Matrix Complexity

For the 44-variable uov-Ip core over $\mathbb F_{256}$, at $\omega=2.81$. All numerical entries are base-two logarithms except degree. Rows and columns describe the batch attaining each route's coefficient-storage peak.

| Route / stage | Field operations | Degree | Rows | Columns | Coefficient bits |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct affine F4 | 133.46 | 27 | 49.67 | 49.67 | 96.57 |
| One guess, separate F4 runs | 134.73 | 23 | 47.13 | 47.08 | 92.70 |
| **Learning and replay** | **128.96** | **26** | **46.65** | **46.46** | **93.25** |
| Homogeneous learning | 128.10 | 26 | 46.65 | 46.46 | 93.25 |
| Affine replay | 127.82 | 26 | 49.58 | 49.61 | 91.35 |

The one-guess row prices 256 sequential assignments at the generic branch cost. Sharing a trace across inconsistent branches instead gives $2^{130.50}$ field operations, still above the zero-guess estimate.

## Summation and storage

The total matrix cost is $T_{\rm learn}+T_{\rm replay}$. Evaluating the stages before rounding gives a combined exponent in $(128.964,128.965)$, reported as 128.96. Each stage includes its own input-matrix work.

$$
\log_2 M_{\rm coefficients}=\max(93.25,91.35)=93.25\text{ bits exponent},
\qquad M_{\rm coefficients}=2^{90.25}\text{ bytes}.
$$

The storage budget counts the retained matrix coefficients. Trace indices and monomial tables are stored separately.

## Two gate conventions

The uniform factor is $2(\log_2 256)^2+\log_2 256=136$. Applying it before rounding gives

$$
\log_2 T_{\rm gate\ equivalents}
\in(128.964+\log_2 136,\;128.965+\log_2 136),
$$

which rounds to 136.05 throughout the interval.

For circuit-specific accounting, we use $(M_{256},S_{256})=(107,115)$ gates for multiplication and a sparse update, respectively. For dense triangular price $D$, residual Schur price $R$, sparse assembly $A$ and sparse update count $U$,

$$
F_{\rm ops}=R+\min\{D,A+2U\},
\qquad
F_{\rm gates}=107R+\min\{107D,107A+115U\}.
$$

The input contributes $107A_2$ per stage. Summing these terms gives an estimated $2^{134.81}$ gates.

## Comparison with direct PWXL

The [UOV v3.0 specification, Table 5 and Section 4.7](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) gives direct PWXL at $2^{146}$ binary gates in the RAM model. Its arithmetic factor is $2r^2+r=136$ for $r=8$, matching the uniform conversion above. The F4 matrix estimate is therefore 9.95 exponent bits below this direct-attack reference.

The specification also gives a MEM-2D increment of 7 exponent bits for direct PWXL, corresponding to approximately $2^{153}$ in that memory-sensitive model. The main comparison uses RAM-model gate counts.

## Change of order

Under the additional shape and stability hypotheses of the change-of-order method, change of order costs $\widetilde O(Dt^{\omega-1})$ field operations with $D=2^{44}$ and $t=\binom{44}{22}$. Before logarithmic factors,

$$
\log_2(Dt^{\omega-1})=44+1.81\log_2\binom{44}{22}\approx118.09.
$$

Sources: [application table and text](../sources/paper/07_applications.tex), [cost conventions and change of order](../sources/paper/app_cost_and_data.tex), [unrounded model interval](../sources/paper/app_lean.tex).
