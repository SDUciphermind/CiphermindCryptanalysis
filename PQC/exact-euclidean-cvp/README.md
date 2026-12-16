# Exact Euclidean CVP

Guowei Liu, Kaijie Jiang and Guoxiao Liu. [Exact Euclidean CVP in 2<sup>0.776n+o(n)</sup> Time](Exact_CVP_0776.pdf).

Theorem 1.1 gives a classical randomized algorithm for arbitrary rational targets. For lattice rank $n$ and input bit length $\ell$, the paper bounds worst-case time and bit space by $2^{0.776n+o(n)}\mathrm{poly}(\ell)$, including preprocessing. The success probability is at least 90% on every valid input.

The previous general time bound was $2^{n+o(n)}$ up to polynomial input-length factors. See [Aggarwal, Dadush and Stephens-Davidowitz, Corollary 6.5](https://arxiv.org/pdf/1504.01995v2#page=21).

[Paper (PDF)](Exact_CVP_0776.pdf) · [LaTeX source](Exact_CVP_0776.tex) · [Verification script](Verify_CVP_0776.py) · [Complete package (ZIP)](Exact_CVP_0776_Verification.zip)

## Numerical verification

Run from this directory with Python 3.10 or later. The script uses only the standard library.

```bash
python3 Verify_CVP_0776.py
python3 Verify_CVP_0776.py --geometry
```

The default checks cover Table 1, related scalar inequalities and the prime counts in Appendix A.4. The second command also checks finite inequalities underlying the geometric inputs. These checks leave the analytical arguments to mathematical review. The script does not implement the CVP search.
