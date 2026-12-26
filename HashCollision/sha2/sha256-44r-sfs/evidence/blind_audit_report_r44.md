# Independent Zero-Import Blind Audit Report — 44-Round SHA-256 SFS Collision

**Audit verdict:** PASS (100% verified from scratch)  
**Target:** First 44 rounds (`start_step = 0`, rounds `0..43`) of the FIPS 180-4 SHA-256 compression function with full modular Davies–Meyer feed-forward  
**Witness file:** `R44_CASCADE_COLLISION_WITNESS.json` (SHA-256: `5ddd94f4dd154d58c995d7d17aa2e48e90928a0ba2b52c11cde99c84fc33297e`)

## Verification Checks Executed
1. **FIPS 180-4 Primitive Self-Test:** Derived `IV` and `K[0..63]` directly from exact integer square/cube roots of the first 64 primes; verified 5 NIST 64-round KAT vectors (`""`, `"abc"`, 56B, 112B, `1M * "a"`) and all 131 length-edge inputs (`0..130` bytes) against Python `hashlib.sha256` -> **PASS**.
2. **Input Structure:** Shared 256-bit `CV`, two distinct non-trivial 512-bit message blocks `M1 != M2` (`W[0..4]` equal, `W[5..15]` distinct, 16/16 nonzero words) -> **PASS**.
3. **44-Round Compression & Feed-Forward:**
   - Pre-feed-forward state `S44`: `6e854fec ec10cec7 1dba9448 75be8514 fb2b9e68 ff241da1 e26336f7 d00d956c`
   - Common Davies–Meyer digest `CF44`: `7590933fc32a5d6ade348abb09dcf7c3bba4e3dd716d7de1bb63ca6f78e577b7`
   - Exact equality `S44(M1) == S44(M2)` and `CF44(CV, M1) == CF44(CV, M2)` -> **PASS**.
4. **State History & Cancellation:**
   - Rounds `0..4`: `dW = 0`, `dS = 0` (5 leading quiet rounds).
   - Rounds `5..28`: working states differ after every round; `W[5..20]` all active (no interior zeros); `W[21..28]` have `dW = 0`; register `h` enters round 29 with `d_mod(h) = 0x80000000` (`00097f1b` vs `80097f1b`).
   - Round `29`: `dW[29] = 0x80000000` (`c31e06d1` vs `431e06d1`) cancels `h` (`0x80000000 + 0x80000000 == 0 mod 2^32`), yielding `S30(M1) == S30(M2)`.
   - Rounds `30..43`: 14 trailing quiet rounds preserve exact equality through `S44`.
5. **Exact Boundary & Negative Controls:**
   - Round 44 (45th round): `W1[44] ^ W2[44] = 0x11002000`, `(W2[44] - W1[44]) mod 2^32 = 0xf1002000`, `CF45(CV, M1) != CF45(CV, M2)` (`max_exact_collision_rounds == 44`) -> **PASS**.
   - Three 1-bit flip sensitivity negative controls (`CV[0]^1`, `M1[0]^1`, `M2[15]^1`): all break collision -> **PASS**.
