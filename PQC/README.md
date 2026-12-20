# Post-Quantum Cryptography

## [Exact Euclidean CVP](exact-euclidean-cvp/)

For unrestricted exact Euclidean CVP, the paper improves the [time bound of Aggarwal, Dadush and Stephens-Davidowitz](https://arxiv.org/pdf/1504.01995v2#page=21) from $2^{n+o(n)}$ to $2^{0.776n+o(n)}$, omitting polynomial factors in the input bit length. Here $n$ is the lattice rank.

[Paper (PDF)](exact-euclidean-cvp/Exact_CVP_0776.pdf) · [LaTeX source](exact-euclidean-cvp/Exact_CVP_0776.tex) · [Numerical checks](exact-euclidean-cvp/Verify_CVP_0776.py) · [Verification package (ZIP)](exact-euclidean-cvp/Exact_CVP_0776_GitHub_upload.zip)

## [UOV · F4 matrix complexity for uov-Ip](uov-ip-f4/)

The paper estimates the cost of the F4 matrix phase at 2<sup>136.05</sup> gate equivalents under its structural assumptions. The [UOV specification](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) estimates direct PWXL at 2<sup>146</sup> gates in the RAM model.

[Paper (PDF)](uov-ip-f4/sources/paper/main.pdf) · [Illustrated overview](uov-ip-f4/abstract_uov_ip_f4_matrix_complexity.md) · [Results and assumptions](uov-ip-f4/REPORT.md) · [Data](uov-ip-f4/data/results.json) · [Original release (ZIP)](uov-Ip_f4mq_release.zip)

Run the consistency checks from the repository root with Python 3.10 or later.

```bash
python3 -X utf8 -B PQC/uov-ip-f4/verify/verify_all.py
```
