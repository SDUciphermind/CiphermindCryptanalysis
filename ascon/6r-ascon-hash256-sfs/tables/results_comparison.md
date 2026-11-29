# Results comparison

All rows concern classical semi-free-start collision targets: the two messages share an attacker-chosen initial state. The older Ascon-Hash convention and NIST Ascon-Hash256 use different serialization and round selections. Concrete 256-bit digests are compared within each stated variant. Sources: [[DEMS19]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-dems19), [[LLLQS25]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25), and [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art).

| Work and scope | Cost / trail metric | Complete collision evidence |
| --- | --- | --- |
| Dobraunig et al., technical report 2019, 4-round legacy Ascon-Hash | Practical; DDT weight 295 | Explicit 4-round SFS pair |
| Liu et al., ToSC 2025(3), presented at FSE 2026; 3-round / 4-round | SAT-based space partitioning; DDT weights 216 / 250 | Explicit 3-round and 4-round SFS pairs |
| This work, 6-round v4.1 | Approximately $2^{45.30}$ p[6]-equivalents, yield-normalized online benchmark | NIST 1, NIST 2, Prefix 1 |
| This work, 6-round v6.5 | Approximately $2^{43.15}$ p[6]-equivalents, yield-normalized online benchmark | 2.15-bit / 4.43-fold calibrated benchmark improvement |
| This work, 6-round v6.5 capture batch | $480.49/3=160.16$ s per collision; observed mean $2^{43.96}$ p[6]-equivalents | NIST 3, NIST 4, NIST 5; RTX 5080 + L20 |

The implementation costs use elapsed time times raw p[6] throughput measured on the same GPUs. Yield-normalized entries rely on the residual-probability model and an equivalent supply of trails. Only 4 trails in the supplied catalog have effective weight 329, the representative benchmark class. The 3-collision batch uses 105 remaining trails of effective weight 331–333 and measures a different population. Preprocessing contributes less than 10 minutes on a multicore CPU; no calibrated common-unit total including that CPU work is available.

The NIST constant sequence is `96 87 78 69 5a 4b`; the prefix sequence is `f0 e1 d2 c3 b4 a5`. All 6 witnesses from this work collide in the full 320-bit internal state before the second permutation and in the full 256-bit digest. NIST 2 and NIST 4 each have a derived 15-byte, 2-padded-block form; the default 16-byte forms use 3 padded blocks. These are 8 message representations of 6 searched witnesses.

Liu et al.'s 5-round free-start result uses a different model and is excluded from this SFS comparison. Their 5-round SFS trails of weights 298 and 310 are discussed as invalid and unresolved, respectively, in Section 4.3.2; they are not complete 5-round SFS collision records.
