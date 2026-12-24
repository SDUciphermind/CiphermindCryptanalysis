# Independent Zero-Import Blind Audit Report — 43-Round SHA-256 SFS Collision

**Audit verdict:** PASS (100% verified from scratch)  
**Target:** First 43 rounds (`start_step = 0`, rounds `0..42`) of the FIPS 180-4 SHA-256 compression function with full modular Davies–Meyer feed-forward  
**Witness file:** `R43_CASCADE_COLLISION_WITNESS.json` (SHA-256: `cb2ae836b9e9a3d560937b2438cc31f57dd23c47b0f7e9d3369a60c6f8215ac0`)

## Verification Checks Executed
1. **FIPS 180-4 Primitive Self-Test:** Derived `IV` and `K[0..63]` directly from exact integer square/cube roots of the first 64 primes; verified 5 NIST 64-round KAT vectors (`""`, `"abc"`, 56B, 112B, `1M * "a"`) and all 131 length-edge inputs (`0..130` bytes) against Python `hashlib.sha256` -> **PASS**.
2. **Input Structure:** Shared 256-bit `CV`, two distinct non-trivial 512-bit message blocks `M1 != M2` (`W[0..3]` equal, `W[4..15]` distinct, 16/16 nonzero words) -> **PASS**.
3. **43-Round Compression & Feed-Forward:**
   - Pre-feed-forward state `S43`: `d57f877a 2717a06b 69058f54 51bd32d0 a4b9ba3e c03b7d0f 08adf2de d9a74626`
   - Common Davies–Meyer digest `CF43`: `07c282f73240d54a031830a8a1c8b93f521dce16bafdc598d9aa4ab178a4b891`
   - Exact equality `S43(M1) == S43(M2)` and `CF43(CV, M1) == CF43(CV, M2)` -> **PASS**.
4. **State History & Cancellation:**
   - Rounds `0..3`: `dW = 0`, `dS = 0` (4 leading quiet rounds).
   - Rounds `4..27`: working states differ after every round; `W[20..27]` have `dW = 0`; register `h` enters round 28 with `d_mod(h) = 0x80000000`.
   - Round `28`: `dW[28] = 0x80000000` cancels `h` (`0x80000000 + 0x80000000 == 0 mod 2^32`), yielding `S29(M1) == S29(M2)`.
   - Rounds `29..42`: 14 trailing quiet rounds preserve exact equality through `S43`.
5. **Exact Boundary & Negative Controls:**
   - Round 43 (44th round): `W1[43] ^ W2[43] = 0x2f006000`, `CF44(CV, M1) != CF44(CV, M2)` (`max_exact_collision_rounds == 43`) -> **PASS**.
   - 1-bit flip sensitivity on `M1`: immediately destroys collision -> **PASS**.
