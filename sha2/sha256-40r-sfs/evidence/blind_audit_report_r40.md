# Blind Zero-Import Verification Report: 40-Step SHA-256 SFS Collision (`PASS`)

- **Verifier**: Independent Zero-Import Clean-Room Verifier
- **Verdict**: **PASS**
- **Witness File**: `workers/verifier_e2/candidate_witness.json` (byte-identical to `01_spec/candidate_witness.json`)
- **Witness SHA-256**: `767e1826401704f3de656931609b4315a7c516c62b87d9d86f6590a5a5346b94`
- **Specification**: `01_spec/SFS_SPEC.md` (FIPS 180-4 reduced-round SHA-256 $CF_R$)

---

## 1. Witness Data
- **Rounds ($R$)**: `40`
- **Chaining Value (`cv_hex`, $H^{(0)}$)**:
  `be92d4fd fda38ba6 6f7de8a6 d140a9da b953322e 52937fd3 215bd349 e99ec1fa`
- **Message Block 1 (`m1_hex`, $M_1$)**:
  `01d3b3f9 a6aca43f f66f7e27 78c385dd 9ea6e274 93248122 4680a0b9 50ce7c9e`
  `020f119d 6ecc4c25 55df1c72 4ec7edd3 4c9cd628 930e723b b46ae5dc 1f5ef330`
- **Message Block 2 (`m2_hex`, $M_2$)**:
  `01d3b3f9 a6aca43f f66f7e27 78c385dd d239c3ab 8ee934df e6bf109b 672537d9`
  `9a2296ef f0af3835 45d79462 4c87acc3 5207cccf f28ef7ab 1bdd1178 34e3954a`

---

## 2. Independent Zero-Import Verification Methodology
1. **Primary standalone verifier** (`workers/verifier_e2/verify_sfs.py`): Pure-stdlib implementation deriving FIPS 180-4 IV and $K_0 \dots K_{63}$ from prime square/cube roots via 60-digit `decimal`, self-tested against `hashlib.sha256` on 64-step FIPS 180-4 vectors (`""`, `"abc"`, 2-block `"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"`, plus 55/56/64-byte edge cases). Exit code `0` (`PASS`).
2. **Signed-bit trail verifier** (`workers/verifier_e2/verify_trail.py --from-witness`): Extracts exact generalized-condition trail $(\nabla A, \nabla E, \nabla W, \nabla T_1, \nabla T_2)$ and validates exact paired-carry DP feasibility across bits $0 \dots 31$ for all 40 steps (E-update, A-update, T1/T2, and message expansion $i=16 \dots 39$) plus boundary conditions. Exit code `0` (`PASS`).
3. **Secondary independent arithmetic cross-check**: Re-implemented $CF_{40}$ using exact integer binary-search prime-root derivation (no `decimal` module, no imports from `verify_sfs.py`), self-tested against `hashlib.sha256`, confirming identical $CF_{40}$ outputs, identical final internal states, and expected divergence at step 40 (`R=41`: `dW_40_xor = 3d5cd3ee`).
4. Note: `coord-cli verify-oracle` reported `No pinned oracle configured`; certification rests on the dual independent zero-import FIPS 180-4 implementations above.

---

## 3. Pass Criteria Checklist (`01_spec/SFS_SPEC.md` §2)
| # | Criterion | Result | Evidence |
|---:|---|:---:|---|
| 1 | $R \in \{1,\dots,64\}$ integer | **PASS** | `rounds = 40` (milestone target $R=40$) |
| 2 | Valid 8-word `cv_hex`, 16-word `m1_hex`, 16-word `m2_hex` | **PASS** | All 40 words are valid 32-bit unsigned hex strings |
| 3 | $M_1 \neq M_2$ | **PASS** | 12 words differ: indices `[4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]` |
| 4 | Identical $H^{(0)}$ and standard FIPS 180-4 $K_0 \dots K_{39}$ | **PASS** | Verified by dual prime-root derivations + 64-step `hashlib.sha256` vectors |
| 5 | $CF_{40}(H^{(0)}, M_1) == CF_{40}(H^{(0)}, M_2)$ | **PASS** | Both outputs = `ab064208 7d3a2118 c46b8421 9c859b05 e0b0cfa6 730fb7c0 80fa95ed f975931b`; final states equal = `ec736d0b 7f969572 54ed9b7b cb44f12b 275d9d78 207c37ed 5f9ec2a4 0fd6d121` |

---

## 4. Differential Summary & Structural Integrity
- **Total Hamming Weights (steps 0..39)**:
  - $\text{HW}(\Delta_\oplus W) = 209$, $\text{HW}(\Delta_+ W) = 228$
  - $\text{HW}(\Delta_\oplus A) = 115$, $\text{HW}(\Delta_\oplus E) = 138$
- **Trail Structure**:
  - Steps `0..3`: zero difference in $W, A, E$.
  - Steps `4..16`: dense message/state perturbation region.
  - Sparse tail: $\Delta_\oplus A_{17} = \texttt{82001020}$ (HW 4), $\Delta_\oplus E_{21} = \texttt{86001060}$ (HW 6), cancelled at step 25 by $\Delta_\oplus W_{25} = \texttt{8e07f1e0}$ ($\Delta_+ W_{25} = \texttt{81fff020}$, cancelling $\Delta_+ W_{16} = \texttt{7e000fe0}$ modulo $2^{32}$ at $W_{32}$).
  - Steps `26..39`: zero difference across all message and state words ($\Delta W = \Delta A = \Delta E = 0$), yielding an exact 40-step SFS collision.
  - At step `40` ($R=41$), $\sigma_0(W_{25})$ re-injects $\Delta_\oplus W_{40} = \texttt{3d5cd3ee}$, breaking collision as mathematically expected.

Full step-by-step tables and machine-readable JSON outputs are saved in:
- `workers/verifier_e2/audit_sfs_report.md`
- `workers/verifier_e2/audit_sfs_result.json`
- `workers/verifier_e2/audit_trail_report.md`
- `workers/verifier_e2/audit_trail_result.json`
