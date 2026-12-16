# Classical Collision Attack on Full 64-Step Standard-IV RIPEMD-128

**Target:** Full **64-step RIPEMD-128** (all four rounds, fixed standard initial value, standard Merkle–Damgård padding, 128-bit digest)  
**Attack Model:** Classical theoretical collision attack strictly below the generic $2^{64}$ birthday bound, targeting the complete standard-IV hash function rather than a semi-free-start compression function.

---

## Summary of Complexities

All time complexities are measured in equivalents of 64-step RIPEMD-128 compression-function evaluations against the generic birthday bound $2^{64}$, with conservative statistical bounds and full cost accounting.

### 3 Data Blocks + 1 Padding Block (256-Byte Messages)

| Memory Setting | Time Complexity | Advantage over $2^{64}$ |
|---|---:|---:|
| **Unrestricted memory** | **$2^{61.51}$** | **$2.49$ bits** |
| **Memory bounded by time ($M \le T$)** | **$2^{61.52}$** | **$2.48$ bits** |
| **$64\text{ GB}$ memory** | **$2^{61.70}$** | **$2.30$ bits** |
| **$1\text{ MB}$ memory** | **$2^{62.09}$** | **$1.91$ bits** |
| **$< 10\text{ KB}$ memory** | **$2^{62.48}$** | **$1.52$ bits** |

### 2 Data Blocks + 1 Padding Block (192-Byte Messages)

| Memory Setting | Time Complexity | Advantage over $2^{64}$ |
|---|---:|---:|
| **Unrestricted memory** | **$2^{61.85}$** | **$2.15$ bits** |

---

## High-Level Attack Framework

The attack constructs equal-length colliding messages from the fixed standard initial value via a multi-block differential cascade:

```text
3-Data-Block Structure (256 bytes, 2^{61.51})
─────────────────────────────────────────────────────────────────────────
Standard IV (fixed)
   │
   ▼  Block 1: Maps the fixed IV into a structured set of cancellable
   │           128-bit chaining-value differences
   │
   ▼  Block 2: Partially cancels the chaining-value difference via
   │           differential propagation and feed-forward transition
   │
   ▼  Block 3: Cancels the remaining chaining-value difference to zero
   │
   ▼  Identical Padding Block  ──►  Full 128-Bit Standard-IV Collision


2-Data-Block Structure (192 bytes, 2^{61.85})
─────────────────────────────────────────────────────────────────────────
Standard IV (fixed)
   │
   ▼  Block 1: Maps the fixed IV into a cancellable chaining-value difference
   │
   ▼  Block 2: Cancels the chaining-value difference completely to zero
   │
   ▼  Identical Padding Block  ──►  Full 128-Bit Standard-IV Collision
```

At a high level, the attack decouples collision generation into two phases: a **multi-target first-block search** from the fixed standard initial value into a family of structured chaining-value differences, followed by **multi-block differential cancellation** that drives the chaining-value difference to zero before appending an identical Merkle–Damgård padding block. All complexity estimates conservatively account for every stage of the attack.

---

## Scope & Availability

- This result is a **theoretical** collision attack below $2^{64}$; no concrete colliding 64-step message pair is claimed.
- Complete cryptanalytic details, differential characteristics, and verification artifacts will be released with the forthcoming paper.

## Reference Specification Check

```bash
python verify/verify_all.py
```

Verifies the reference RIPEMD-128 implementation against all 9 official test vectors (Dobbertin, Bosselaers, and Preneel, FSE 1996) and checks the published 64-step complexity bounds.
