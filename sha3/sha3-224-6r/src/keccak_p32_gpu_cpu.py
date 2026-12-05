#!/usr/bin/env python3
"""
High-Throughput 6-Round (and Arbitrary-Round) FIPS-202 SHA3-224 Evaluator
for RTX 3060 Ti GPU (CuPy RawKernel + NVRTC + PTX lop3/funnelshift) and Multi-Core CPU (NumPy/MP),
plus Exact Model A (56,064 Bitwise Ops) Operation Counter.

Calibrated bit-for-bit against:
  oracle/sha3_224_6r_oracle.py (SHA-256: 0892c3cff7322466760f21d8ab4a88cca0fa5cd52cb9c3198dcc2a63d11cff6f)
  and NIST FIPS 202 24-round hashlib.sha3_224 KATs.

Hardware Guardrails (Local Workstation):
  - GPU: RTX 3060 Ti 8GB -> hard CuPy MemoryPool cap at 95% (7782 MiB).
  - CPU: i7-12700 (12C/20T) -> hard worker cap at <= 18 processes/threads.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

# ---------------------------------------------------------------------------
# FIPS-202 Constants & Model A Bitwise Accounting Constants
# ---------------------------------------------------------------------------
MASK64 = (1 << 64) - 1
RATE_LANES = 18
STATE_LANES = 25
MAX_CPU_WORKERS = 18
GPU_VRAM_LIMIT_BYTES = int(8192 * 1024 * 1024 * 0.95)  # 7782.4 MiB (95% cap)

# Model A ([GLST22] ASIACRYPT 2022 standard bitwise-op unit):
# Per round: theta = 4*320 + 2*1600 = 4,480; chi = 3*1600 = 4,800; iota = 64 -> 9,344 bit ops/round.
# 6 rounds = 6 * 9,344 = 56,064 bit ops.
BIT_OPS_PER_ROUND_GLST22 = 9344
BIT_OPS_PER_6R_KECCAK = 56064
# Minimal-gate alternative (theta = 50*64 = 3,200; chi = 75*64 = 4,800; iota = 64 -> 8,064/round -> 48,384/6r)
BIT_OPS_PER_6R_MINIMAL = 48384

RC_U64: Tuple[int, ...] = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)

RHO_OFFSETS: Tuple[int, ...] = (
     0,  1, 62, 28, 27,
    36, 44,  6, 55, 20,
     3, 10, 43, 25, 39,
    41, 45, 15, 21,  8,
    18,  2, 61, 56, 14,
)

PI_DST: Tuple[int, ...] = tuple(
    y + 5 * ((2 * x + 3 * y) % 5)
    for y in range(5)
    for x in range(5)
)


# ---------------------------------------------------------------------------
# Model A Exact Bitwise-Op Counter
# ---------------------------------------------------------------------------
class ModelACounter:
    """Exact bitwise-op counter calibrated to Model A (56,064 bit ops = 1 6r Keccak-f[1600])."""

    __slots__ = ("bit_xors", "bit_ands", "bit_nots", "word64_ops")

    def __init__(self) -> None:
        self.bit_xors = 0
        self.bit_ands = 0
        self.bit_nots = 0
        self.word64_ops = 0

    def add_word64_xor(self, count: int = 1) -> None:
        self.word64_ops += count
        self.bit_xors += 64 * count

    def add_word64_and(self, count: int = 1) -> None:
        self.word64_ops += count
        self.bit_ands += 64 * count

    def add_word64_not(self, count: int = 1) -> None:
        self.word64_ops += count
        self.bit_nots += 64 * count

    def add_bit_ops(self, xors: int = 0, ands: int = 0, nots: int = 0) -> None:
        self.bit_xors += xors
        self.bit_ands += ands
        self.bit_nots += nots

    @property
    def total_bit_ops(self) -> int:
        return self.bit_xors + self.bit_ands + self.bit_nots

    @property
    def evals_6r_model_a(self) -> float:
        return self.total_bit_ops / BIT_OPS_PER_6R_KECCAK

    @property
    def log2_evals_6r_model_a(self) -> float:
        v = self.evals_6r_model_a
        return math.log2(v) if v > 0 else float("-inf")

    @property
    def evals_6r_minimal(self) -> float:
        return self.total_bit_ops / BIT_OPS_PER_6R_MINIMAL

    def summary(self) -> Dict[str, Any]:
        return {
            "total_bit_ops": self.total_bit_ops,
            "bit_xors": self.bit_xors,
            "bit_ands": self.bit_ands,
            "bit_nots": self.bit_nots,
            "word64_ops": self.word64_ops,
            "unit_bit_ops_6r_model_a": BIT_OPS_PER_6R_KECCAK,
            "evals_6r_model_a": self.evals_6r_model_a,
            "log2_evals_6r_model_a": round(self.log2_evals_6r_model_a, 4) if self.total_bit_ops > 0 else None,
            "evals_6r_minimal_48384": self.evals_6r_minimal,
        }


def model_a_evals_from_ops(bit_ops: int = 0, word64_ops: int = 0) -> Dict[str, float]:
    tot = int(bit_ops) + 64 * int(word64_ops)
    ev = tot / BIT_OPS_PER_6R_KECCAK
    return {
        "total_bit_ops": float(tot),
        "evals_6r_model_a": ev,
        "log2_evals_6r_model_a": math.log2(ev) if ev > 0 else float("-inf"),
    }


# ---------------------------------------------------------------------------
# CPU NumPy Vectorized Evaluator (1-core & <=18-process Multi-Core)
# ---------------------------------------------------------------------------
def _np_rotl64(x: np.ndarray, shift: int) -> np.ndarray:
    s = shift & 63
    if s == 0:
        return x
    return (x << np.uint64(s)) | (x >> np.uint64(64 - s))


def cpu_keccak_f1600_numpy(
    states_u64: np.ndarray,
    rounds: int = 6,
    digest_only: bool = True,
) -> np.ndarray:
    """
    Vectorized NumPy Keccak-f[1600] over batch of N states.
    states_u64: shape (N, 18) [zero-IV auto-padded] or (N, 25), dtype uint64.
    Returns:
      - if digest_only: shape (N, 4) uint64 (lanes 0,1,2 and low 32 bits of lane 3)
      - else: shape (N, 25) uint64 full state.
    """
    arr = np.asarray(states_u64, dtype=np.uint64)
    if arr.ndim != 2 or arr.shape[1] not in (18, 25):
        raise ValueError(f"Expected shape (N, 18) or (N, 25), got {arr.shape}")
    n = arr.shape[0]
    if arr.shape[1] == 18:
        st = np.zeros((25, n), dtype=np.uint64)
        st[:18, :] = arr.T
    else:
        st = arr.T.copy()

    b = np.empty((25, n), dtype=np.uint64)
    c = np.empty((5, n), dtype=np.uint64)
    d = np.empty((5, n), dtype=np.uint64)

    for r in range(rounds):
        # Theta
        for x in range(5):
            c[x] = st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20]
        for x in range(5):
            d[x] = c[(x - 1) % 5] ^ _np_rotl64(c[(x + 1) % 5], 1)
        # Rho + Pi
        for idx in range(25):
            x = idx % 5
            tmp = st[idx] ^ d[x]
            s = RHO_OFFSETS[idx]
            b[PI_DST[idx]] = _np_rotl64(tmp, s) if s else tmp
        # Chi
        for y in range(5):
            base = 5 * y
            b0, b1, b2, b3, b4 = b[base], b[base + 1], b[base + 2], b[base + 3], b[base + 4]
            st[base + 0] = b0 ^ ((~b1) & b2)
            st[base + 1] = b1 ^ ((~b2) & b3)
            st[base + 2] = b2 ^ ((~b3) & b4)
            st[base + 3] = b3 ^ ((~b4) & b0)
            st[base + 4] = b4 ^ ((~b0) & b1)
        # Iota
        st[0] ^= np.uint64(RC_U64[r])

    if digest_only:
        out = np.empty((n, 4), dtype=np.uint64)
        out[:, 0] = st[0]
        out[:, 1] = st[1]
        out[:, 2] = st[2]
        out[:, 3] = st[3] & np.uint64(0xFFFFFFFF)
        return out
    return st.T.copy()


def _mp_worker_bench(args: Tuple[int, int, int, int]) -> Tuple[int, int]:
    """Worker for multi-process CPU 6-round throughput benchmark (strict 1-thread BLAS/OMP)."""
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    worker_id, batch_size, n_iters, rounds = args
    rng_base = np.arange(batch_size, dtype=np.uint64) + np.uint64(worker_id * 1_000_000)
    states = np.zeros((batch_size, 18), dtype=np.uint64)
    states[:, 0] = rng_base * np.uint64(0x9E3779B97F4A7C15)
    states[:, 17] = np.uint64(0x8600000000000000)  # valid 143B p=8 padding
    acc = np.uint64(0)
    for it in range(n_iters):
        states[:, 1] = np.uint64(it)
        dig = cpu_keccak_f1600_numpy(states, rounds=rounds, digest_only=True)
        acc ^= np.bitwise_xor.reduce(dig[:, 0])
    return batch_size * n_iters, int(acc)


def _mp_worker_eval(args: Tuple[np.ndarray, int, bool]) -> np.ndarray:
    chunk, rounds, digest_only = args
    return cpu_keccak_f1600_numpy(chunk, rounds=rounds, digest_only=digest_only)


def cpu_keccak_f1600_multiprocess(
    states_u64: np.ndarray,
    rounds: int = 6,
    digest_only: bool = True,
    workers: int = MAX_CPU_WORKERS,
) -> np.ndarray:
    """Multi-process CPU batch evaluation capped at <= 18 workers."""
    workers = max(1, min(int(workers), MAX_CPU_WORKERS))
    arr = np.asarray(states_u64, dtype=np.uint64)
    if workers == 1 or arr.shape[0] < 4096:
        return cpu_keccak_f1600_numpy(arr, rounds=rounds, digest_only=digest_only)
    chunks = np.array_split(arr, workers)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        parts = list(ex.map(_mp_worker_eval, [(c, rounds, digest_only) for c in chunks if len(c) > 0]))
    return np.concatenate(parts, axis=0)


# ---------------------------------------------------------------------------
# CUDA RawKernel Engine (RTX 3060 Ti, CuPy 14.2.0 + NVRTC + PTX lop3/shf)
# ---------------------------------------------------------------------------
_GPU_INITIALIZED = False
_CUDA_KERNELS: Dict[str, Any] = {}

_CUDA_SOURCE = r'''
typedef unsigned long long u64;
typedef unsigned int u32;

__device__ __constant__ u64 KECCAK_RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
    0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008AULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800AULL, 0x800000008000000AULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};

__device__ __forceinline__ u32 lop3_chi32(u32 a, u32 b, u32 c) {
    u32 r;
    // a ^ ((~b) & c): truth table 0xF0 ^ (0x33 & 0xAA) = 0xD2
    asm("lop3.b32 %0, %1, %2, %3, 0xD2;" : "=r"(r) : "r"(a), "r"(b), "r"(c));
    return r;
}

__device__ __forceinline__ u32 lop3_xor3_32(u32 a, u32 b, u32 c) {
    u32 r;
    // a ^ b ^ c: truth table 0x96
    asm("lop3.b32 %0, %1, %2, %3, 0x96;" : "=r"(r) : "r"(a), "r"(b), "r"(c));
    return r;
}

__device__ __forceinline__ u64 chi64(u64 a, u64 b, u64 c) {
    u32 al = (u32)a, ah = (u32)(a >> 32);
    u32 bl = (u32)b, bh = (u32)(b >> 32);
    u32 cl = (u32)c, ch = (u32)(c >> 32);
    u32 rl = lop3_chi32(al, bl, cl);
    u32 rh = lop3_chi32(ah, bh, ch);
    return ((u64)rh << 32) | (u64)rl;
}

__device__ __forceinline__ u64 xor5_64(u64 a, u64 b, u64 c, u64 d, u64 e) {
    u32 t1l = lop3_xor3_32((u32)a, (u32)b, (u32)c);
    u32 t1h = lop3_xor3_32((u32)(a >> 32), (u32)(b >> 32), (u32)(c >> 32));
    u32 rl = lop3_xor3_32(t1l, (u32)d, (u32)e);
    u32 rh = lop3_xor3_32(t1h, (u32)(d >> 32), (u32)(e >> 32));
    return ((u64)rh << 32) | (u64)rl;
}

template<int S>
__device__ __forceinline__ u64 rotl64_t(u64 x) {
    if (S == 0) return x;
    u32 lo = (u32)x;
    u32 hi = (u32)(x >> 32);
    if (S == 32) {
        return ((u64)lo << 32) | (u64)hi;
    } else if (S < 32) {
        u32 nlo = __funnelshift_l(hi, lo, S);
        u32 nhi = __funnelshift_l(lo, hi, S);
        return ((u64)nhi << 32) | (u64)nlo;
    } else {
        const int s2 = S - 32;
        u32 nlo = __funnelshift_l(lo, hi, s2);
        u32 nhi = __funnelshift_l(hi, lo, s2);
        return ((u64)nhi << 32) | (u64)nlo;
    }
}

__device__ __forceinline__ void keccak_round_reg(u64 A[25], u64 rc) {
    u64 C0 = xor5_64(A[0], A[5], A[10], A[15], A[20]);
    u64 C1 = xor5_64(A[1], A[6], A[11], A[16], A[21]);
    u64 C2 = xor5_64(A[2], A[7], A[12], A[17], A[22]);
    u64 C3 = xor5_64(A[3], A[8], A[13], A[18], A[23]);
    u64 C4 = xor5_64(A[4], A[9], A[14], A[19], A[24]);

    u64 D0 = C4 ^ rotl64_t<1>(C1);
    u64 D1 = C0 ^ rotl64_t<1>(C2);
    u64 D2 = C1 ^ rotl64_t<1>(C3);
    u64 D3 = C2 ^ rotl64_t<1>(C4);
    u64 D4 = C3 ^ rotl64_t<1>(C0);

    // Rho + Pi directly into B[0..24] (PI_DST[x + 5*y] = y + 5*((2*x + 3*y) % 5))
    u64 B0  = A[0] ^ D0;
    u64 B10 = rotl64_t<1>(A[1] ^ D1);
    u64 B20 = rotl64_t<62>(A[2] ^ D2);
    u64 B5  = rotl64_t<28>(A[3] ^ D3);
    u64 B15 = rotl64_t<27>(A[4] ^ D4);

    u64 B16 = rotl64_t<36>(A[5] ^ D0);
    u64 B1  = rotl64_t<44>(A[6] ^ D1);
    u64 B11 = rotl64_t<6>(A[7] ^ D2);
    u64 B21 = rotl64_t<55>(A[8] ^ D3);
    u64 B6  = rotl64_t<20>(A[9] ^ D4);

    u64 B7  = rotl64_t<3>(A[10] ^ D0);
    u64 B17 = rotl64_t<10>(A[11] ^ D1);
    u64 B2  = rotl64_t<43>(A[12] ^ D2);
    u64 B12 = rotl64_t<25>(A[13] ^ D3);
    u64 B22 = rotl64_t<39>(A[14] ^ D4);

    u64 B23 = rotl64_t<41>(A[15] ^ D0);
    u64 B8  = rotl64_t<45>(A[16] ^ D1);
    u64 B18 = rotl64_t<15>(A[17] ^ D2);
    u64 B3  = rotl64_t<21>(A[18] ^ D3);
    u64 B13 = rotl64_t<8>(A[19] ^ D4);

    u64 B14 = rotl64_t<18>(A[20] ^ D0);
    u64 B24 = rotl64_t<2>(A[21] ^ D1);
    u64 B9  = rotl64_t<61>(A[22] ^ D2);
    u64 B19 = rotl64_t<56>(A[23] ^ D3);
    u64 B4  = rotl64_t<14>(A[24] ^ D4);

    // Chi + Iota using PTX lop3.b32
    A[0]  = chi64(B0,  B1,  B2)  ^ rc;
    A[1]  = chi64(B1,  B2,  B3);
    A[2]  = chi64(B2,  B3,  B4);
    A[3]  = chi64(B3,  B4,  B0);
    A[4]  = chi64(B4,  B0,  B1);

    A[5]  = chi64(B5,  B6,  B7);
    A[6]  = chi64(B6,  B7,  B8);
    A[7]  = chi64(B7,  B8,  B9);
    A[8]  = chi64(B8,  B9,  B5);
    A[9]  = chi64(B9,  B5,  B6);

    A[10] = chi64(B10, B11, B12);
    A[11] = chi64(B11, B12, B13);
    A[12] = chi64(B12, B13, B14);
    A[13] = chi64(B13, B14, B10);
    A[14] = chi64(B14, B10, B11);

    A[15] = chi64(B15, B16, B17);
    A[16] = chi64(B16, B17, B18);
    A[17] = chi64(B17, B18, B19);
    A[18] = chi64(B18, B19, B15);
    A[19] = chi64(B19, B15, B16);

    A[20] = chi64(B20, B21, B22);
    A[21] = chi64(B21, B22, B23);
    A[22] = chi64(B22, B23, B24);
    A[23] = chi64(B23, B24, B20);
    A[24] = chi64(B24, B20, B21);
}

extern "C" __global__ void keccak_batch_kernel(
    const u64* __restrict__ in_states,
    u64* __restrict__ out_buf,
    int n_items,
    int in_lanes,
    int rounds,
    int digest_only
) {
    int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n_items) return;

    u64 A[25];
    const u64* src = in_states + ((size_t)tid * in_lanes);
    #pragma unroll
    for (int i = 0; i < 18; ++i) A[i] = src[i];
    if (in_lanes == 25) {
        #pragma unroll
        for (int i = 18; i < 25; ++i) A[i] = src[i];
    } else {
        #pragma unroll
        for (int i = 18; i < 25; ++i) A[i] = 0ULL;
    }

    if (rounds == 6) {
        keccak_round_reg(A, 0x0000000000000001ULL);
        keccak_round_reg(A, 0x0000000000008082ULL);
        keccak_round_reg(A, 0x800000000000808AULL);
        keccak_round_reg(A, 0x8000000080008000ULL);
        keccak_round_reg(A, 0x000000000000808BULL);
        keccak_round_reg(A, 0x0000000080000001ULL);
    } else {
        for (int r = 0; r < rounds; ++r) {
            keccak_round_reg(A, KECCAK_RC[r]);
        }
    }

    if (digest_only) {
        u64* dst = out_buf + ((size_t)tid * 4);
        dst[0] = A[0];
        dst[1] = A[1];
        dst[2] = A[2];
        dst[3] = A[3] & 0xFFFFFFFFULL;
    } else {
        u64* dst = out_buf + ((size_t)tid * 25);
        #pragma unroll
        for (int i = 0; i < 25; ++i) dst[i] = A[i];
    }
}

// Pure-silicon sustained 6-round SHA3-224 benchmark kernel (counter mode, zero PCIe transfer)
extern "C" __global__ void keccak_6r_bench_kernel(
    u64 seed,
    int iters_per_thread,
    u64* __restrict__ out_sink
) {
    int tid = blockIdx.x * blockDim.x + threadIdx.x;
    u64 acc = 0ULL;
    u64 ctr = seed + ((u64)tid << 20);

    for (int it = 0; it < iters_per_thread; ++it) {
        u64 A[25];
        A[0] = ctr + (u64)it;
        A[1] = acc;
        #pragma unroll
        for (int i = 2; i < 17; ++i) A[i] = 0ULL;
        A[17] = 0x8600000000000000ULL;  // valid 143B FIPS-202 padding
        #pragma unroll
        for (int i = 18; i < 25; ++i) A[i] = 0ULL;

        keccak_round_reg(A, 0x0000000000000001ULL);
        keccak_round_reg(A, 0x0000000000008082ULL);
        keccak_round_reg(A, 0x800000000000808AULL);
        keccak_round_reg(A, 0x8000000080008000ULL);
        keccak_round_reg(A, 0x000000000000808BULL);
        keccak_round_reg(A, 0x0000000080000001ULL);

        acc ^= A[0] ^ A[1] ^ A[2] ^ (A[3] & 0xFFFFFFFFULL);
    }
    out_sink[tid] = acc;
}

// Zero-host-transfer affine subspace Period-p (p=32 or 16) internal-differential scanner
extern "C" __global__ void keccak_p32_subspace_scan_kernel(
    const u64* __restrict__ base_rate18,
    const u64* __restrict__ basis_rate18,  // shape (K, 18)
    const u64* __restrict__ target_diff25, // shape (25,) expected (A ^ rotl(A, period)) at target_round
    int n_basis,
    u64 start_idx,
    u64 total_samples,
    int target_round,
    int period,
    int max_hits,
    u64* __restrict__ hit_indices,
    u64* __restrict__ hit_digests4,
    unsigned int* __restrict__ hit_count
) {
    u64 tid = (u64)blockIdx.x * blockDim.x + threadIdx.x;
    u64 stride = (u64)gridDim.x * blockDim.x;

    // Cache base in registers
    u64 base[18];
    #pragma unroll
    for (int i = 0; i < 18; ++i) base[i] = base_rate18[i];

    u64 tdiff[25];
    #pragma unroll
    for (int i = 0; i < 25; ++i) tdiff[i] = target_diff25[i];

    for (u64 off = tid; off < total_samples; off += stride) {
        u64 idx = start_idx + off;
        u64 A[25];
        #pragma unroll
        for (int i = 0; i < 18; ++i) A[i] = base[i];
        #pragma unroll
        for (int i = 18; i < 25; ++i) A[i] = 0ULL;

        u64 m = idx;
        while (m != 0ULL) {
            int b = __ffsll((long long)m) - 1;
            m &= (m - 1ULL);
            if (b < n_basis) {
                const u64* bv = basis_rate18 + ((size_t)b * 18);
                #pragma unroll
                for (int i = 0; i < 18; ++i) A[i] ^= bv[i];
            }
        }

        for (int r = 0; r < target_round; ++r) {
            keccak_round_reg(A, KECCAK_RC[r]);
        }

        u64 diff_or = 0ULL;
        if (period == 32) {
            #pragma unroll
            for (int i = 0; i < 25; ++i) {
                u64 d = A[i] ^ rotl64_t<32>(A[i]);
                diff_or |= (d ^ tdiff[i]);
            }
        } else {
            // period == 16
            #pragma unroll
            for (int i = 0; i < 25; ++i) {
                u64 d = A[i] ^ rotl64_t<16>(A[i]);
                diff_or |= (d ^ tdiff[i]);
            }
        }

        if (diff_or == 0ULL) {
            // Finish remaining rounds up to 6 for full 224-bit digest
            for (int r = target_round; r < 6; ++r) {
                keccak_round_reg(A, KECCAK_RC[r]);
            }
            unsigned int slot = atomicAdd(hit_count, 1U);
            if ((int)slot < max_hits) {
                hit_indices[slot] = idx;
                hit_digests4[slot * 4 + 0] = A[0];
                hit_digests4[slot * 4 + 1] = A[1];
                hit_digests4[slot * 4 + 2] = A[2];
                hit_digests4[slot * 4 + 3] = A[3] & 0xFFFFFFFFULL;
            }
        }
    }
}
'''


def init_gpu_pool(limit_bytes: int = GPU_VRAM_LIMIT_BYTES) -> Any:
    """Initialize CuPy with the mandatory 95% VRAM cap (7782 MiB on RTX 3060 Ti)."""
    global _GPU_INITIALIZED
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import cupy as cp
    if not _GPU_INITIALIZED:
        pool = cp.cuda.MemoryPool()
        cp.cuda.set_allocator(pool.malloc)
        pool.set_limit(size=int(limit_bytes))
        _GPU_INITIALIZED = True
    return cp


def _get_cuda_kernel(name: str) -> Any:
    cp = init_gpu_pool()
    if name not in _CUDA_KERNELS:
        _CUDA_KERNELS[name] = cp.RawKernel(_CUDA_SOURCE, name)
    return _CUDA_KERNELS[name]


def gpu_keccak_f1600_batch(
    states_u64: np.ndarray,
    rounds: int = 6,
    digest_only: bool = True,
    block_size: int = 256,
) -> np.ndarray:
    """
    GPU-accelerated FIPS-202 Keccak-f[1600] evaluator on RTX 3060 Ti.
    Accepts (N, 18) zero-IV rate lanes or (N, 25) full state lanes (numpy uint64 or cupy ndarray).
    Returns numpy uint64 array of shape (N, 4) [if digest_only] or (N, 25).
    """
    cp = init_gpu_pool()
    kern = _get_cuda_kernel("keccak_batch_kernel")
    arr_gpu = cp.asarray(states_u64, dtype=cp.uint64, order="C")
    if arr_gpu.ndim != 2 or arr_gpu.shape[1] not in (18, 25):
        raise ValueError(f"Expected shape (N, 18) or (N, 25), got {arr_gpu.shape}")
    n_items, in_lanes = int(arr_gpu.shape[0]), int(arr_gpu.shape[1])
    out_cols = 4 if digest_only else 25
    out_gpu = cp.empty((n_items, out_cols), dtype=cp.uint64)
    grid = ((n_items + block_size - 1) // block_size,)
    kern(grid, (block_size,), (arr_gpu, out_gpu, n_items, in_lanes, int(rounds), 1 if digest_only else 0))
    cp.cuda.Stream.null.synchronize()
    return cp.asnumpy(out_gpu)


def gpu_p32_subspace_scan(
    base_rate18: Sequence[int],
    basis_rate18: Sequence[Sequence[int]],
    n_samples: int,
    target_round: int = 3,
    target_diff25: Optional[Sequence[int]] = None,
    period: int = 32,
    start_idx: int = 0,
    max_hits: int = 4096,
) -> Dict[str, Any]:
    """
    Zero-host-transfer RTX 3060 Ti affine subspace scanner.
    Evaluates M(idx) = base_rate18 ^ XOR_{b: (idx>>b)&1} basis_rate18[b] for idx in [start_idx, start_idx+n_samples),
    checks Period-`period` (32 or 16) internal difference at `target_round` against `target_diff25` (default all-zero),
    and returns all hit indices + their 6-round SHA3-224 digests.
    """
    if period not in (16, 32):
        raise ValueError(f"period must be 16 or 32, got {period}")
    cp = init_gpu_pool()
    kern = _get_cuda_kernel("keccak_p32_subspace_scan_kernel")

    base_arr = cp.asarray(np.array(base_rate18, dtype=np.uint64).reshape(18))
    basis_np = np.array(basis_rate18, dtype=np.uint64)
    if basis_np.size == 0:
        basis_np = np.zeros((1, 18), dtype=np.uint64)
        n_basis = 0
    else:
        basis_np = basis_np.reshape(-1, 18)
        n_basis = int(basis_np.shape[0])
    basis_arr = cp.asarray(basis_np, order="C")

    if target_diff25 is None:
        tdiff_arr = cp.zeros(25, dtype=cp.uint64)
    else:
        tdiff_arr = cp.asarray(np.array(target_diff25, dtype=np.uint64).reshape(25))

    hit_indices = cp.empty(max_hits, dtype=cp.uint64)
    hit_digests = cp.empty((max_hits, 4), dtype=cp.uint64)
    hit_count = cp.zeros(1, dtype=cp.uint32)

    # 38 SMs * 4 blocks/SM * 256 threads = 38,912 resident threads (capped by n_samples)
    threads_per_block = 256
    n_blocks = min(38 * 8, max(1, (int(n_samples) + threads_per_block - 1) // threads_per_block))

    t0 = time.perf_counter()
    kern(
        (n_blocks,),
        (threads_per_block,),
        (
            base_arr, basis_arr, tdiff_arr,
            int(n_basis), np.uint64(start_idx), np.uint64(n_samples),
            int(target_round), int(period), int(max_hits),
            hit_indices, hit_digests, hit_count,
        ),
    )
    cp.cuda.Stream.null.synchronize()
    elapsed_s = time.perf_counter() - t0

    total_hits = int(hit_count.get()[0])
    stored = min(total_hits, max_hits)
    return {
        "n_samples": int(n_samples),
        "total_hits": total_hits,
        "stored_hits": stored,
        "elapsed_s": elapsed_s,
        "rate_evals_per_sec": float(n_samples) / max(elapsed_s, 1e-9),
        "hit_indices": cp.asnumpy(hit_indices[:stored]).tolist(),
        "hit_digests": cp.asnumpy(hit_digests[:stored]).tolist(),
    }


def gpu_benchmark_6r(
    n_threads: int = 38 * 8 * 256,
    iters_per_thread: int = 2048,
    batch_transfer_n: int = 1 << 20,
) -> Dict[str, Any]:
    """Benchmark RTX 3060 Ti sustained 6-round SHA3-224 throughput (on-device compute + host-batched)."""
    cp = init_gpu_pool()
    kern = _get_cuda_kernel("keccak_6r_bench_kernel")
    sink = cp.empty(n_threads, dtype=cp.uint64)
    threads_per_block = 256
    grid = ((n_threads + threads_per_block - 1) // threads_per_block,)

    # Warmup
    kern(grid, (threads_per_block,), (np.uint64(1), 8, sink))
    cp.cuda.Stream.null.synchronize()

    # Timed sustained run (3 reps, report median)
    total_evals = int(n_threads) * int(iters_per_thread)
    rates = []
    xor_checksum = 0
    for rep in range(3):
        t0 = time.perf_counter()
        kern(grid, (threads_per_block,), (np.uint64(rep + 42), int(iters_per_thread), sink))
        cp.cuda.Stream.null.synchronize()
        dt = time.perf_counter() - t0
        rates.append(total_evals / dt)
        xor_checksum ^= int(np.bitwise_xor.reduce(cp.asnumpy(sink)))

    rates.sort()
    sustained_rate = rates[1]

    # Also measure end-to-end host->GPU->host batch throughput
    host_states = np.zeros((batch_transfer_n, 18), dtype=np.uint64)
    host_states[:, 0] = np.arange(batch_transfer_n, dtype=np.uint64)
    host_states[:, 17] = np.uint64(0x8600000000000000)
    _ = gpu_keccak_f1600_batch(host_states[:1024], rounds=6, digest_only=True)  # warmup
    t0 = time.perf_counter()
    digs = gpu_keccak_f1600_batch(host_states, rounds=6, digest_only=True)
    dt_batch = time.perf_counter() - t0
    batch_rate = batch_transfer_n / dt_batch

    return {
        "device": "NVIDIA GeForce RTX 3060 Ti",
        "vram_pool_cap_mib": round(GPU_VRAM_LIMIT_BYTES / (1024 * 1024), 1),
        "compute_total_evals": total_evals,
        "gpu_ondevice_6r_hashes_per_sec": sustained_rate,
        "gpu_ondevice_log2_hashes_per_sec": round(math.log2(sustained_rate), 3),
        "gpu_host_batch_n": batch_transfer_n,
        "gpu_host_batch_6r_hashes_per_sec": batch_rate,
        "gpu_host_batch_log2_hashes_per_sec": round(math.log2(batch_rate), 3),
        "anti_dce_checksum": hex(xor_checksum ^ int(digs[0, 0])),
    }


def benchmark_cpu(
    scalar_n: int = 2000,
    numpy_batch: int = 8192,
    numpy_iters: int = 48,
    mp_workers: int = MAX_CPU_WORKERS,
) -> Dict[str, Any]:
    """Benchmark 1-core Python oracle, 1-core NumPy vectorized, and 18-process NumPy 6-round SHA3-224."""
    mp_workers = max(1, min(int(mp_workers), MAX_CPU_WORKERS))
    oracle = _load_locked_oracle()

    # 1. Pure-Python 1-core oracle scalar rate
    st0 = oracle.sha3_224_single_block_state_from_bytes(b"benchmark_6r_1core")
    t0 = time.perf_counter()
    acc = 0
    for i in range(scalar_n):
        st0[0] = i
        out = oracle.keccak_f1600(st0, rounds=6)
        acc ^= out[0]
    dt_scalar = time.perf_counter() - t0
    scalar_rate = scalar_n / dt_scalar

    # 2. 1-core NumPy vectorized rate
    _mp_worker_bench((0, numpy_batch, 4, 6))  # warmup
    t0 = time.perf_counter()
    n1, acc1 = _mp_worker_bench((0, numpy_batch, numpy_iters, 6))
    dt_np1 = time.perf_counter() - t0
    np1_rate = n1 / dt_np1

    # 3. 18-process NumPy vectorized rate (pre-warmed pool, <= 18 thread quota)
    with ProcessPoolExecutor(max_workers=mp_workers) as ex:
        # Warmup spawn so we measure steady-state compute throughput
        list(ex.map(_mp_worker_bench, [(w, 1024, 2, 6) for w in range(mp_workers)]))
        t0 = time.perf_counter()
        results = list(ex.map(_mp_worker_bench, [(w, numpy_batch, numpy_iters, 6) for w in range(mp_workers)]))
        dt_mp = time.perf_counter() - t0
    n_mp = sum(r[0] for r in results)
    mp_rate = n_mp / dt_mp

    return {
        "cpu_1core_python_oracle_6r_hashes_per_sec": scalar_rate,
        "cpu_1core_numpy_6r_hashes_per_sec": np1_rate,
        "cpu_18proc_numpy_workers": mp_workers,
        "cpu_18proc_numpy_6r_hashes_per_sec": mp_rate,
        "cpu_18proc_scaling_factor": round(mp_rate / max(np1_rate, 1e-9), 2),
        "anti_dce": hex(acc ^ acc1 ^ results[0][1]),
    }


# ---------------------------------------------------------------------------
# Strict Verification Against Locked oracle/sha3_224_6r_oracle.py & FIPS-202
# ---------------------------------------------------------------------------
def _load_locked_oracle():
    spec_dir = Path(__file__).resolve().parents[1] / "oracle"
    if str(spec_dir) not in sys.path:
        sys.path.insert(0, str(spec_dir))
    import sha3_224_6r_oracle as oracle
    return oracle


def verify_against_oracle(n_random: int = 2048) -> Dict[str, Any]:
    """Verify CPU-NumPy and GPU-CuPy RawKernel bit-for-bit against locked oracle & 24r NIST KATs."""
    oracle = _load_locked_oracle()
    rng = np.random.default_rng(20261202)

    # 1. Verify 24-round NIST KATs (single-block messages) on both CPU-NumPy and GPU-CuPy
    kat_msgs = [b"", b"abc", b"The quick brown fox jumps over the lazy dog", bytes(range(143)), b"A" * 143]
    kat_states = np.array([oracle.sha3_224_single_block_state_from_bytes(m)[:18] for m in kat_msgs], dtype=np.uint64)
    cpu_24 = cpu_keccak_f1600_numpy(kat_states, rounds=24, digest_only=True)
    gpu_24 = gpu_keccak_f1600_batch(kat_states, rounds=24, digest_only=True)
    for idx, msg in enumerate(kat_msgs):
        exp_bytes = hashlib.sha3_224(msg).digest()
        for label, row in (("cpu_numpy", cpu_24[idx]), ("gpu_cupy", gpu_24[idx])):
            got_bytes = (
                int(row[0]).to_bytes(8, "little")
                + int(row[1]).to_bytes(8, "little")
                + int(row[2]).to_bytes(8, "little")
                + (int(row[3]) & 0xFFFFFFFF).to_bytes(4, "little")
            )
            if got_bytes != exp_bytes:
                raise AssertionError(f"24r NIST KAT mismatch ({label}, msg_idx={idx}): got={got_bytes.hex()} exp={exp_bytes.hex()}")

    # 2. Verify n_random single-block zero-IV states on rounds 1..6 (full 25-lane state & 224-bit digest)
    rand_rate = rng.integers(0, 1 << 64, size=(n_random, 18), dtype=np.uint64)
    rand_rate[:, 17] = (rand_rate[:, 17] & np.uint64(0x00FFFFFFFFFFFFFF)) | np.uint64(0x8600000000000000)

    cpu_6_full = cpu_keccak_f1600_numpy(rand_rate, rounds=6, digest_only=False)
    gpu_6_full = gpu_keccak_f1600_batch(rand_rate, rounds=6, digest_only=False)
    if not np.array_equal(cpu_6_full, gpu_6_full):
        raise AssertionError("CPU-NumPy vs GPU-CuPy 6-round full 25-lane state mismatch!")

    cpu_6_dig = cpu_keccak_f1600_numpy(rand_rate, rounds=6, digest_only=True)
    gpu_6_dig = gpu_keccak_f1600_batch(rand_rate, rounds=6, digest_only=True)
    if not np.array_equal(cpu_6_dig, gpu_6_dig):
        raise AssertionError("CPU-NumPy vs GPU-CuPy 6-round digest mismatch!")

    # Cross-check 64 random states directly against pure-Python locked oracle across rounds 1..6
    for i in range(64):
        st_in = [int(x) for x in rand_rate[i]] + [0] * 7
        ref_6 = oracle.keccak_f1600(st_in, rounds=6)
        if [int(x) for x in gpu_6_full[i]] != ref_6:
            raise AssertionError(f"GPU vs locked oracle 6-round mismatch at sample {i}")
        ref_dig = oracle.state_to_digest224_bytes(ref_6)
        gpu_dig = (
            int(gpu_6_dig[i, 0]).to_bytes(8, "little")
            + int(gpu_6_dig[i, 1]).to_bytes(8, "little")
            + int(gpu_6_dig[i, 2]).to_bytes(8, "little")
            + int(gpu_6_dig[i, 3]).to_bytes(4, "little")
        )
        if gpu_dig != ref_dig:
            raise AssertionError(f"GPU digest vs locked oracle mismatch at sample {i}")

    # 3. Verify gpu_p32_subspace_scan on a 10-bit test subspace (checking exact hit at idx=373)
    base_rate = [int(x) for x in rand_rate[0]]
    basis = [[int(x) for x in rand_rate[k + 1]] for k in range(10)]
    for b in basis:
        b[17] &= 0x00FFFFFFFFFFFFFF  # preserve 143B padding
    target_idx = 373
    chosen = list(base_rate)
    for bit in range(10):
        if (target_idx >> bit) & 1:
            chosen = [chosen[j] ^ basis[bit][j] for j in range(18)]
    ref_r3 = oracle.keccak_f1600(chosen + [0] * 7, rounds=3)
    ref_diff3 = [x ^ oracle.rotl64(x, 32) for x in ref_r3]
    ref_r6 = oracle.keccak_f1600(chosen + [0] * 7, rounds=6)
    scan_res = gpu_p32_subspace_scan(base_rate, basis, n_samples=1024, target_round=3, target_diff25=ref_diff3, period=32)
    if target_idx not in scan_res["hit_indices"]:
        raise AssertionError(f"gpu_p32_subspace_scan missed planted hit {target_idx}: {scan_res}")
    pos = scan_res["hit_indices"].index(target_idx)
    exp_dig4 = [ref_r6[0], ref_r6[1], ref_r6[2], ref_r6[3] & 0xFFFFFFFF]
    if scan_res["hit_digests"][pos] != exp_dig4:
        raise AssertionError("gpu_p32_subspace_scan digest mismatch on planted hit!")

    return {
        "nist_24r_kats_passed": len(kat_msgs),
        "random_6r_cpu_gpu_exact_match": n_random,
        "oracle_6r_exact_crosscheck": 64,
        "gpu_subspace_scan_planted_hit_ok": True,
        "model_a_unit_6r_bit_ops": BIT_OPS_PER_6R_KECCAK,
        "verified": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verified GPU/CPU 6-round SHA3-224 engine & benchmarks")
    parser.add_argument("--verify", action="store_true", help="Verify CPU & GPU kernels bit-for-bit against locked oracle")
    parser.add_argument("--bench", action="store_true", help="Run 1-core CPU, 18-process CPU, and RTX 3060 Ti GPU benchmarks")
    parser.add_argument("--all", action="store_true", help="Run both verify and bench")
    args = parser.parse_args()

    out: Dict[str, Any] = {}
    if args.verify or args.all or (not args.verify and not args.bench):
        out["verification"] = verify_against_oracle()
    if args.bench or args.all:
        out["cpu_benchmark"] = benchmark_cpu()
        out["gpu_benchmark"] = gpu_benchmark_6r()
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
