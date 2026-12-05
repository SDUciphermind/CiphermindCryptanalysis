#!/usr/bin/env python3
"""
High-Speed Packed-uint64 GF(2) Linear Algebra, GPU Batch Solver,
and Quadratic-System Isotropic / Symplectic Subspace Linearizer.

Designed for 6-round SHA3-224 algebraic connectors (572..1152 variables) and
2.5-round / 3-round Round-2 chi_2 (k3) quadratic equation absorption.

Features:
  1. Packed-uint64 NumPy RREF, rank, nullspace, affine solver A x = b,
     incremental basis insertion, and affine subspace intersection (exact Model A
     word64_xor accounting built in).
  2. CuPy RawKernel GPU Batch GF(2) RREF solver for solving hundreds/thousands
     of independent 572-variable systems simultaneously on RTX 3060 Ti (with
     95% VRAM pool cap = 7782 MiB).
  3. Exact Symplectic (Dickson) Decomposition of GF(2) quadratic forms,
     Low-Rank Factor Linearization, Greedy Isotropic Subspace Builder,
     and O(d^2) Algebraic Universal Proof verifier for 2^d-size affine subspaces.
"""

from __future__ import annotations

import argparse
import json
import math
import time
import warnings
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

BIT_OPS_PER_6R_KECCAK = 56064
GPU_VRAM_LIMIT_BYTES = int(8192 * 1024 * 1024 * 0.95)  # 7782.4 MiB


# ---------------------------------------------------------------------------
# Bit-Packing Helpers (uint8 bit-matrix <-> packed uint64 words)
# ---------------------------------------------------------------------------
def pack_bits_u64(bits: np.ndarray) -> Tuple[np.ndarray, int]:
    """
    Pack a 2D (M, N) binary array (0/1) into shape (M, ceil(N/64)) uint64 array.
    Bit c of row r lives at word (c >> 6), bit position (c & 63).
    """
    arr = np.asarray(bits, dtype=np.uint8)
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    m, n = arr.shape
    n_words = (n + 63) // 64
    if n_words == 0:
        return np.zeros((m, 0), dtype=np.uint64), n
    pad_bytes = n_words * 8
    packed_bytes = np.packbits(arr & np.uint8(1), axis=1, bitorder="little")
    if packed_bytes.shape[1] < pad_bytes:
        padded = np.zeros((m, pad_bytes), dtype=np.uint8)
        padded[:, : packed_bytes.shape[1]] = packed_bytes
    else:
        padded = np.ascontiguousarray(packed_bytes)
    return padded.view(np.uint64).copy(), n


def unpack_bits_u64(packed: np.ndarray, n_cols: int) -> np.ndarray:
    """Unpack (M, n_words) uint64 packed array back to (M, n_cols) uint8 (0/1)."""
    p = np.ascontiguousarray(packed, dtype=np.uint64)
    if p.ndim == 1:
        p = p.reshape(1, -1)
    if n_cols == 0:
        return np.zeros((p.shape[0], 0), dtype=np.uint8)
    raw_bytes = p.view(np.uint8)
    bits = np.unpackbits(raw_bytes, axis=1, bitorder="little")
    return bits[:, :n_cols].copy()


def pack_augmented_u64(A_bits: np.ndarray, b_bits: np.ndarray) -> Tuple[np.ndarray, int]:
    """Pack [A | b] into uint64 words; column n_vars holds RHS b."""
    A = np.asarray(A_bits, dtype=np.uint8)
    b = np.asarray(b_bits, dtype=np.uint8).reshape(-1, 1)
    if A.shape[0] != b.shape[0]:
        raise ValueError(f"Row mismatch: A has {A.shape[0]}, b has {b.shape[0]}")
    aug = np.concatenate([A & np.uint8(1), b & np.uint8(1)], axis=1)
    return pack_bits_u64(aug)


# ---------------------------------------------------------------------------
# Ultra-Fast Packed-uint64 NumPy GF(2) RREF, Rank, Nullspace & Affine Solver
# ---------------------------------------------------------------------------
def gf2_rref_packed(
    packed: np.ndarray,
    n_cols: int,
    max_pivot_col: Optional[int] = None,
    in_place: bool = False,
    track_ops: bool = False,
) -> Tuple[np.ndarray, List[int], int]:
    """
    Vectorized packed-uint64 Gauss-Jordan RREF over GF(2).
    Returns (rref_packed, pivot_cols, word64_xors).
    - `max_pivot_col`: stop pivoting before this column (e.g. n_vars for augmented [A|b]).
    """
    M = packed if in_place else np.array(packed, dtype=np.uint64, copy=True)
    n_rows, n_words = M.shape
    limit_col = n_cols if max_pivot_col is None else min(n_cols, max_pivot_col)

    pivot_cols: List[int] = []
    word64_xors = 0
    row = 0

    for col in range(limit_col):
        if row >= n_rows:
            break
        w = col >> 6
        bit = np.uint64(1) << np.uint64(col & 63)

        # Find first nonzero entry at or below `row`
        col_slice = M[row:, w] & bit
        nz = np.flatnonzero(col_slice)
        if nz.size == 0:
            continue

        piv = row + int(nz[0])
        if piv != row:
            tmp = M[row].copy()
            M[row] = M[piv]
            M[piv] = tmp

        # Eliminate this column from all other rows in ONE vectorized XOR pass
        elim_mask = (M[:, w] & bit) != 0
        elim_mask[row] = False
        if np.any(elim_mask):
            if track_ops:
                word64_xors += int(np.count_nonzero(elim_mask)) * n_words
            M[elim_mask] ^= M[row]

        pivot_cols.append(col)
        row += 1

    return M, pivot_cols, word64_xors


def gf2_rank(A: np.ndarray) -> int:
    """Exact GF(2) rank of a binary (M, N) array."""
    P, n_cols = pack_bits_u64(A)
    _, pivots, _ = gf2_rref_packed(P, n_cols, in_place=True, track_ops=False)
    return len(pivots)


def gf2_solve_affine(
    A_bits: np.ndarray,
    b_bits: np.ndarray,
    track_ops: bool = True,
) -> Dict[str, Any]:
    """
    Solve A x = b over GF(2) using packed-uint64 Gauss-Jordan elimination.
    Returns:
      consistent: bool
      rank: int
      nullity: int
      x0: np.ndarray shape (n_vars,) uint8 (particular solution, or None if inconsistent)
      basis: np.ndarray shape (nullity, n_vars) uint8 (nullspace basis vectors)
      pivot_cols: List[int]
      free_cols: List[int]
      word64_xors: int
      model_a_evals_6r: float
    """
    A = np.asarray(A_bits, dtype=np.uint8)
    b = np.asarray(b_bits, dtype=np.uint8).reshape(-1)
    n_eqs, n_vars = A.shape
    if n_eqs == 0:
        return {
            "consistent": True,
            "rank": 0,
            "nullity": n_vars,
            "x0": np.zeros(n_vars, dtype=np.uint8),
            "basis": np.eye(n_vars, dtype=np.uint8),
            "pivot_cols": [],
            "free_cols": list(range(n_vars)),
            "word64_xors": 0,
            "model_a_evals_6r": 0.0,
        }

    P, tot_cols = pack_augmented_u64(A, b)
    R, pivot_cols, w_xors = gf2_rref_packed(P, tot_cols, max_pivot_col=n_vars, in_place=True, track_ops=track_ops)
    rank = len(pivot_cols)

    # Check consistency: rows rank..n_eqs-1 must have RHS bit == 0
    rhs_w = n_vars >> 6
    rhs_bit = np.uint64(1) << np.uint64(n_vars & 63)
    if rank < n_eqs and np.any((R[rank:, rhs_w] & rhs_bit) != 0):
        return {
            "consistent": False,
            "rank": rank,
            "nullity": n_vars - rank,
            "x0": None,
            "basis": np.zeros((0, n_vars), dtype=np.uint8),
            "pivot_cols": pivot_cols,
            "free_cols": [],
            "word64_xors": w_xors,
            "model_a_evals_6r": (64.0 * w_xors) / BIT_OPS_PER_6R_KECCAK,
        }

    piv_set = set(pivot_cols)
    free_cols = [c for c in range(n_vars) if c not in piv_set]
    nullity = len(free_cols)

    # Extract particular solution x0 (set all free variables to 0)
    x0 = np.zeros(n_vars, dtype=np.uint8)
    rhs_vals = ((R[:rank, rhs_w] & rhs_bit) != 0).astype(np.uint8)
    if rank > 0:
        x0[pivot_cols] = rhs_vals

    # Extract nullspace basis: for each free col f, basis[k, f] = 1 and basis[k, pivot_cols[r]] = R[r, f]
    basis = np.zeros((nullity, n_vars), dtype=np.uint8)
    if nullity > 0:
        R_bits = unpack_bits_u64(R[:rank], n_vars)
        piv_arr = np.array(pivot_cols, dtype=np.intp)
        free_arr = np.array(free_cols, dtype=np.intp)
        basis[np.arange(nullity), free_arr] = 1
        if rank > 0:
            basis[:, piv_arr] = R_bits[:, free_arr].T

    return {
        "consistent": True,
        "rank": rank,
        "nullity": nullity,
        "x0": x0,
        "basis": basis,
        "pivot_cols": pivot_cols,
        "free_cols": free_cols,
        "word64_xors": w_xors,
        "model_a_evals_6r": (64.0 * w_xors) / BIT_OPS_PER_6R_KECCAK,
    }


def gf2_nullspace(A_bits: np.ndarray) -> np.ndarray:
    """Return nullspace basis of A over GF(2), shape (nullity, n_vars) uint8."""
    A = np.asarray(A_bits, dtype=np.uint8)
    b = np.zeros(A.shape[0], dtype=np.uint8)
    return gf2_solve_affine(A, b, track_ops=False)["basis"]


def gf2_subspace_intersection(
    x0_a: np.ndarray,
    basis_a: np.ndarray,
    x0_b: np.ndarray,
    basis_b: np.ndarray,
) -> Dict[str, Any]:
    """
    Exact intersection of two affine subspaces over GF(2):
      S_a = x0_a + span(basis_a),  S_b = x0_b + span(basis_b).
    Returns {"nonempty": bool, "dim": int, "x0": ..., "basis": ...}.
    """
    xa = np.asarray(x0_a, dtype=np.uint8).reshape(-1) & 1
    xb = np.asarray(x0_b, dtype=np.uint8).reshape(-1) & 1
    Ba = np.asarray(basis_a, dtype=np.uint8) & 1
    Bb = np.asarray(basis_b, dtype=np.uint8) & 1
    da, n = Ba.shape
    db = Bb.shape[0]
    # Solve Ba^T u + Bb^T v = xa ^ xb
    M = np.concatenate([Ba.T, Bb.T], axis=1)
    rhs = xa ^ xb
    sol = gf2_solve_affine(M, rhs, track_ops=False)
    if not sol["consistent"]:
        return {"nonempty": False, "dim": -1, "x0": None, "basis": np.zeros((0, n), dtype=np.uint8)}
    u0 = sol["x0"][:da]
    x_int = (xa ^ ((u0 @ Ba) & 1)).astype(np.uint8)
    if sol["nullity"] == 0:
        return {"nonempty": True, "dim": 0, "x0": x_int, "basis": np.zeros((0, n), dtype=np.uint8)}
    u_basis = sol["basis"][:, :da]
    raw_b = (u_basis @ Ba) & 1
    # Reduce raw_b to linearly independent basis
    P, nc = pack_bits_u64(raw_b)
    R, pivs, _ = gf2_rref_packed(P, nc, in_place=True, track_ops=False)
    b_int = unpack_bits_u64(R[: len(pivs)], nc)
    return {"nonempty": True, "dim": len(pivs), "x0": x_int, "basis": b_int}


class IncrementalGF2Basis:
    """O(rank * n_words) incremental GF(2) linear-independence & equation-consistency engine."""

    def __init__(self, n_vars: int, with_rhs: bool = True) -> None:
        self.n_vars = n_vars
        self.with_rhs = with_rhs
        self.tot_cols = n_vars + (1 if with_rhs else 0)
        self.n_words = (self.tot_cols + 63) // 64
        self.pivots: Dict[int, np.ndarray] = {}
        self.word64_xors = 0

    def _pack_row(self, coeffs: np.ndarray, rhs: int = 0) -> np.ndarray:
        row = np.zeros(self.n_words, dtype=np.uint64)
        nz = np.flatnonzero(coeffs)
        for c in nz:
            row[int(c) >> 6] |= np.uint64(1) << np.uint64(int(c) & 63)
        if self.with_rhs and (rhs & 1):
            row[self.n_vars >> 6] |= np.uint64(1) << np.uint64(self.n_vars & 63)
        return row

    def try_add_equation(self, coeffs: np.ndarray, rhs: int = 0, commit: bool = True) -> str:
        """
        Test/add a linear equation `coeffs . x = rhs` over GF(2).
        Returns:
          - "INCONSISTENT": contradicts existing equations (never committed).
          - "REDUNDANT": linearly implied (0-rank harvest!).
          - "ADDED": linearly independent (rank += 1 if commit=True).
        """
        row = self._pack_row(coeffs, rhs)
        # Reduce against existing pivots in ascending pivot order
        for pcol, prow in self.pivots.items():
            if row[pcol >> 6] & (np.uint64(1) << np.uint64(pcol & 63)):
                row ^= prow
                self.word64_xors += self.n_words

        # Find lowest set bit in variable range [0, n_vars)
        new_piv = -1
        for w in range((self.n_vars + 63) // 64):
            val = int(row[w])
            if w == (self.n_vars >> 6) and (self.n_vars & 63):
                val &= (1 << (self.n_vars & 63)) - 1
            if val:
                lsb = (val & -val).bit_length() - 1
                new_piv = (w << 6) + lsb
                break

        if new_piv < 0:
            if self.with_rhs and (row[self.n_vars >> 6] & (np.uint64(1) << np.uint64(self.n_vars & 63))):
                return "INCONSISTENT"
            return "REDUNDANT"

        if commit:
            self.pivots[new_piv] = row
        return "ADDED"

    @property
    def rank(self) -> int:
        return len(self.pivots)


# ---------------------------------------------------------------------------
# GPU Batch GF(2) RREF Solver (CuPy RawKernel on RTX 3060 Ti)
# ---------------------------------------------------------------------------
_GPU_GF2_INIT = False
_GPU_GF2_KERNEL = None

_CUDA_GF2_BATCH_SRC = r'''
typedef unsigned long long u64;

// Each CUDA block solves ONE packed-uint64 GF(2) RREF system of shape (n_rows, n_words).
// Threads within the block parallelize row elimination across all rows simultaneously!
extern "C" __global__ void gf2_batch_rref_kernel(
    u64* __restrict__ mats,      // shape (batch, n_rows, n_words)
    int* __restrict__ ranks_out, // shape (batch,)
    int batch,
    int n_rows,
    int n_words,
    int max_pivot_col
) {
    int b = blockIdx.x;
    if (b >= batch) return;

    u64* M = mats + ((size_t)b * n_rows * n_words);
    __shared__ int s_piv_row;
    __shared__ u64 s_piv_buf[32]; // supports up to 32*64 = 2048 columns!

    int cur_row = 0;
    for (int col = 0; col < max_pivot_col && cur_row < n_rows; ++col) {
        int w = col >> 6;
        u64 bit = 1ULL << (col & 63);

        if (threadIdx.x == 0) {
            int found = -1;
            for (int r = cur_row; r < n_rows; ++r) {
                if (M[(size_t)r * n_words + w] & bit) {
                    found = r;
                    break;
                }
            }
            s_piv_row = found;
            if (found >= 0) {
                if (found != cur_row) {
                    for (int k = 0; k < n_words; ++k) {
                        u64 tmp = M[(size_t)cur_row * n_words + k];
                        u64 fv  = M[(size_t)found * n_words + k];
                        M[(size_t)cur_row * n_words + k] = fv;
                        M[(size_t)found * n_words + k]   = tmp;
                        s_piv_buf[k] = fv;
                    }
                } else {
                    for (int k = 0; k < n_words; ++k) {
                        s_piv_buf[k] = M[(size_t)cur_row * n_words + k];
                    }
                }
            }
        }
        __syncthreads();

        if (s_piv_row < 0) continue;

        // Parallel elimination across all rows != cur_row
        for (int r = threadIdx.x; r < n_rows; r += blockDim.x) {
            if (r != cur_row && (M[(size_t)r * n_words + w] & bit)) {
                u64* row_ptr = M + ((size_t)r * n_words);
                for (int k = 0; k < n_words; ++k) {
                    row_ptr[k] ^= s_piv_buf[k];
                }
            }
        }
        __syncthreads();
        cur_row++;
    }

    if (threadIdx.x == 0) {
        ranks_out[b] = cur_row;
    }
}
'''


def gpu_gf2_batch_rref_packed(
    packed_batch: np.ndarray,
    max_pivot_col: int,
    threads_per_block: int = 256,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Solve `B` independent packed-uint64 GF(2) RREF systems simultaneously on RTX 3060 Ti!
    packed_batch: shape (B, n_rows, n_words) uint64 (n_words <= 32, i.e., <= 2048 cols).
    Returns (rref_batch, ranks) on host as numpy arrays.
    """
    global _GPU_GF2_INIT, _GPU_GF2_KERNEL
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import cupy as cp
    if not _GPU_GF2_INIT:
        pool = cp.cuda.MemoryPool()
        cp.cuda.set_allocator(pool.malloc)
        pool.set_limit(size=GPU_VRAM_LIMIT_BYTES)
        _GPU_GF2_KERNEL = cp.RawKernel(_CUDA_GF2_BATCH_SRC, "gf2_batch_rref_kernel")
        _GPU_GF2_INIT = True

    arr = np.ascontiguousarray(packed_batch, dtype=np.uint64)
    if arr.ndim != 3:
        raise ValueError(f"Expected 3D (batch, n_rows, n_words), got {arr.shape}")
    batch, n_rows, n_words = arr.shape
    if n_words > 32:
        raise ValueError(f"GPU shared pivot buffer supports n_words <= 32 (2048 cols), got {n_words}")

    d_mats = cp.asarray(arr)
    d_ranks = cp.empty(batch, dtype=np.int32)
    _GPU_GF2_KERNEL(
        (batch,),
        (threads_per_block,),
        (d_mats, d_ranks, int(batch), int(n_rows), int(n_words), int(max_pivot_col)),
    )
    cp.cuda.Stream.null.synchronize()
    return cp.asnumpy(d_mats), cp.asnumpy(d_ranks)


# ---------------------------------------------------------------------------
# Quadratic GF(2) System & Symplectic / Isotropic Subspace Linearizer
# ---------------------------------------------------------------------------
class QuadraticFormGF2:
    """
    Exact GF(2) degree-<=2 Boolean polynomial on n variables:
      q(v) = const ^ (lin . v) ^ sum_{i < j} Q[i, j] v_i v_j.
    Stores:
      - const: int (0 or 1)
      - lin: np.ndarray shape (n,) uint8
      - Q_upper: np.ndarray shape (n, n) uint8 (strictly upper triangular)
      - S: np.ndarray shape (n, n) uint8 symmetric alternating polar matrix S = Q_upper ^ Q_upper.T
           satisfying q(u ^ w) = q(u) ^ q(w) ^ const ^ (u^T S w).
    """

    def __init__(self, n_vars: int, const: int = 0, lin: Optional[np.ndarray] = None, Q_upper: Optional[np.ndarray] = None) -> None:
        self.n_vars = int(n_vars)
        self.const = int(const) & 1
        self.lin = np.zeros(self.n_vars, dtype=np.uint8) if lin is None else (np.asarray(lin, dtype=np.uint8).reshape(self.n_vars) & 1).copy()
        if Q_upper is None:
            self.Q_upper = np.zeros((self.n_vars, self.n_vars), dtype=np.uint8)
        else:
            Q = np.asarray(Q_upper, dtype=np.uint8) & 1
            # Fold diagonal into linear term (since v_i^2 = v_i over GF(2))
            self.lin ^= np.diag(Q)
            # Fold lower triangle into upper triangle
            upper = np.triu(Q, k=1) ^ np.triu(Q.T, k=1)
            self.Q_upper = upper.astype(np.uint8)
        self.S = (self.Q_upper ^ self.Q_upper.T).astype(np.uint8)

    @classmethod
    def from_bilinear_pairs(
        cls,
        n_vars: int,
        pairs: Sequence[Tuple[np.ndarray, int, np.ndarray, int]],
        lin: Optional[np.ndarray] = None,
        const: int = 0,
    ) -> "QuadraticFormGF2":
        """
        Build q(v) = const ^ (lin . v) ^ sum_k (a_k . v ^ ca_k) * (b_k . v ^ cb_k).
        Ideal for Keccak chi_1 -> B_2 -> chi_2 equations!
        """
        c = int(const) & 1
        lv = np.zeros(n_vars, dtype=np.uint8) if lin is None else (np.asarray(lin, dtype=np.uint8) & 1).copy()
        Q = np.zeros((n_vars, n_vars), dtype=np.uint8)
        for a_vec, ca, b_vec, cb in pairs:
            a = np.asarray(a_vec, dtype=np.uint8).reshape(n_vars) & 1
            b = np.asarray(b_vec, dtype=np.uint8).reshape(n_vars) & 1
            ca &= 1
            cb &= 1
            c ^= (ca & cb)
            if cb:
                lv ^= a
            if ca:
                lv ^= b
            Q ^= np.outer(a, b).astype(np.uint8)
        return cls(n_vars, const=c, lin=lv, Q_upper=Q)

    def eval_vec(self, v: np.ndarray) -> int:
        x = np.asarray(v, dtype=np.uint8).reshape(self.n_vars) & 1
        val = self.const ^ int((self.lin @ x) & 1)
        # Quadratic part: x^T Q_upper x mod 2
        qx = (self.Q_upper @ x) & 1
        val ^= int((x @ qx) & 1)
        return val & 1

    def eval_batch(self, V: np.ndarray) -> np.ndarray:
        """Evaluate q on batch V of shape (B, n_vars) uint8 -> (B,) uint8."""
        X = np.asarray(V, dtype=np.uint8) & 1
        lin_part = (X.astype(np.uint32) @ self.lin.astype(np.uint32)) & 1
        QX = (X.astype(np.uint32) @ self.Q_upper.T.astype(np.uint32)) & 1
        quad_part = np.sum(X.astype(np.uint32) * QX, axis=1) & 1
        return ((self.const ^ lin_part ^ quad_part) & 1).astype(np.uint8)

    def symplectic_decomposition(self) -> Tuple[List[Tuple[np.ndarray, np.ndarray]], int]:
        """
        Exact alternating-matrix (Dickson / symplectic) decomposition over GF(2):
          S = sum_{k=1}^{r} (p_k q_k^T ^ q_k p_k^T)
        where rank(S) = 2*r.
        Fixing the r linear forms {p_k . v = gamma_k} (OR {q_k . v = gamma_k})
        collapses q(v) into a PURE LINEAR equation over the remaining n - r variables!
        Returns (pairs=[(p_1, q_1), ..., (p_r, q_r)], half_rank=r).
        """
        M = self.S.copy()
        n = self.n_vars
        pairs: List[Tuple[np.ndarray, np.ndarray]] = []
        while True:
            # Find any nonzero entry M[i, j] == 1 (must have i != j since diag(M) == 0)
            nz = np.argwhere(M)
            if nz.size == 0:
                break
            i, j = int(nz[0, 0]), int(nz[0, 1])
            p = M[i].copy()  # row i (note p[j] == 1, p[i] == 0)
            q = M[j].copy()  # row j (note q[i] == 1, q[j] == 0)
            pairs.append((p, q))
            # Subtract rank-2 alternating form (p q^T ^ q p^T)
            M ^= (np.outer(p, q) ^ np.outer(q, p)).astype(np.uint8)
        return pairs, len(pairs)


def verify_quadratic_subspace(
    forms: Sequence[QuadraticFormGF2],
    x0: np.ndarray,
    basis: np.ndarray,
    spot_checks: int = 128,
) -> Dict[str, Any]:
    """
    100% MATHEMATICAL UNIVERSAL PROOF over ALL 2^d vectors in affine subspace V = x0 + span(basis)!
    A degree-<=2 form q vanishes identically on x0 + span(w_1..w_d) IF AND ONLY IF:
      (1) q(x0) == 0,
      (2) q(x0 ^ w_i) == 0 for all i in 0..d-1,
      (3) w_i^T S w_j == 0 for all 0 <= i < j < d.
    """
    x0 = np.asarray(x0, dtype=np.uint8).reshape(-1) & 1
    B = np.asarray(basis, dtype=np.uint8) & 1
    d = B.shape[0]
    n_forms = len(forms)

    const_fails = 0
    lin_fails = 0
    bilin_fails = 0
    for q in forms:
        if q.eval_vec(x0) != 0:
            const_fails += 1
        if d > 0:
            shifted = B ^ x0[None, :]
            lin_fails += int(np.count_nonzero(q.eval_batch(shifted)))
            # Bilinear Gram matrix G = B @ S @ B.T mod 2 (must be all-zero!)
            G = ((B.astype(np.uint32) @ q.S.astype(np.uint32)) % 2 @ B.T.astype(np.uint32)) % 2
            bilin_fails += int(np.count_nonzero(np.triu(G, k=1)))

    # Also spot-check random points in x0 + span(B)
    rng = np.random.default_rng(1337)
    spot_fails = 0
    if d > 0 and spot_checks > 0:
        coeffs = rng.integers(0, 2, size=(spot_checks, d), dtype=np.uint8)
        pts = (x0[None, :] ^ ((coeffs.astype(np.uint32) @ B.astype(np.uint32)) & 1)).astype(np.uint8)
        for q in forms:
            spot_fails += int(np.count_nonzero(q.eval_batch(pts)))

    rank_basis = gf2_rank(B) if d > 0 else 0
    all_ok = (const_fails == 0 and lin_fails == 0 and bilin_fails == 0 and spot_fails == 0 and rank_basis == d)
    return {
        "n_forms": n_forms,
        "subspace_dim": d,
        "basis_full_rank": rank_basis == d,
        "const_fails": const_fails,
        "lin_fails": lin_fails,
        "bilin_fails": bilin_fails,
        "spot_checks": spot_checks,
        "spot_fails": spot_fails,
        "universally_zero_on_2_to_d": all_ok,
    }


def linearize_quadratic_system_symplectic(
    forms: Sequence[QuadraticFormGF2],
    seed: int = 0,
    max_restarts: int = 8,
) -> Dict[str, Any]:
    """
    Algorithm 1 (Low-Rank / Symplectic Linearizer):
    Decomposes every quadratic form q_k via exact Dickson symplectic decomposition
      S_k = sum_j (p_{k,j} q_{k,j}^T ^ q_{k,j} p_{k,j}^T).
    Greedily picks one linear form per symplectic pair (preferring forms already in
    the current constraint span so shared chi_1 variables cost 0 extra DoF!).
    After fixing those linear forms to random/chosen constants, EVERY q_k collapses
    into a pure linear equation! Solves the resulting affine linear system to produce
    an affine subspace V = x0 + span(basis) on which ALL q_k == 0 identically!
    """
    if not forms:
        raise ValueError("Need at least one QuadraticFormGF2")
    n = forms[0].n_vars
    m = len(forms)

    # Compute exact symplectic pairs for each form
    all_pairs: List[Tuple[int, np.ndarray, np.ndarray]] = []
    half_ranks = []
    for k, q in enumerate(forms):
        pairs, hr = q.symplectic_decomposition()
        half_ranks.append(hr)
        for p, r in pairs:
            all_pairs.append((k, p, r))

    # Greedily select one vector per pair minimizing incremental rank (0-rank harvest!)
    inc = IncrementalGF2Basis(n, with_rhs=False)
    chosen_rows: List[np.ndarray] = []
    for _k, p, r in all_pairs:
        sp = inc.try_add_equation(p, commit=False)
        if sp == "REDUNDANT":
            continue
        sr = inc.try_add_equation(r, commit=False)
        if sr == "REDUNDANT":
            continue
        # Both add 1 rank; pick sparser one (heuristically shares more structure)
        pick = p if int(np.count_nonzero(p)) <= int(np.count_nonzero(r)) else r
        inc.try_add_equation(pick, commit=True)
        chosen_rows.append(pick)

    A_fix = np.array(chosen_rows, dtype=np.uint8) if chosen_rows else np.zeros((0, n), dtype=np.uint8)
    n_fix = A_fix.shape[0]
    rng = np.random.default_rng(seed)

    best_res: Optional[Dict[str, Any]] = None
    for attempt in range(max_restarts):
        b_fix = np.zeros(n_fix, dtype=np.uint8) if attempt == 0 else rng.integers(0, 2, size=n_fix, dtype=np.uint8)
        sol_fix = gf2_solve_affine(A_fix, b_fix, track_ops=True)
        if not sol_fix["consistent"]:
            continue
        x_base = sol_fix["x0"]
        B_sub = sol_fix["basis"]  # shape (d0, n)
        d0 = B_sub.shape[0]

        # On v = x_base ^ (u @ B_sub), EVERY form q_k is now guaranteed PURELY AFFINE in u!
        # Compute its exact constant c'_k = q_k(x_base) and linear row L'_k[i] = q_k(x_base ^ B_sub[i]) ^ c'_k
        A_lin = np.zeros((m, d0), dtype=np.uint8)
        b_lin = np.zeros(m, dtype=np.uint8)
        shifted = B_sub ^ x_base[None, :] if d0 > 0 else np.zeros((0, n), dtype=np.uint8)
        for k, q in enumerate(forms):
            c0 = q.eval_vec(x_base)
            b_lin[k] = c0
            if d0 > 0:
                A_lin[k] = q.eval_batch(shifted) ^ c0

        sol_lin = gf2_solve_affine(A_lin, b_lin, track_ops=True)
        if not sol_lin["consistent"]:
            continue

        # Map back to original n-variable space
        u0 = sol_lin["x0"]
        x0 = (x_base ^ ((u0.astype(np.uint32) @ B_sub.astype(np.uint32)) & 1)).astype(np.uint8) if d0 > 0 else x_base
        if sol_lin["nullity"] > 0:
            basis = ((sol_lin["basis"].astype(np.uint32) @ B_sub.astype(np.uint32)) & 1).astype(np.uint8)
        else:
            basis = np.zeros((0, n), dtype=np.uint8)

        ver = verify_quadratic_subspace(forms, x0, basis, spot_checks=64)
        res = {
            "method": "symplectic_linearization",
            "success": bool(ver["universally_zero_on_2_to_d"]),
            "n_vars": n,
            "n_forms": m,
            "form_half_ranks": half_ranks,
            "linearization_constraints": n_fix,
            "final_dim": int(basis.shape[0]),
            "x0": x0,
            "basis": basis,
            "attempts": attempt + 1,
            "total_word64_xors": sol_fix["word64_xors"] + sol_lin["word64_xors"],
            "verification": ver,
        }
        if best_res is None or res["final_dim"] > best_res["final_dim"]:
            best_res = res
        if res["success"]:
            break

    if best_res is not None:
        return best_res
    return {
        "method": "symplectic_linearization",
        "success": False,
        "n_vars": n,
        "n_forms": m,
        "form_half_ranks": half_ranks,
        "linearization_constraints": n_fix,
        "final_dim": -1,
        "x0": None,
        "basis": np.zeros((0, n), dtype=np.uint8),
        "attempts": max_restarts,
    }


def linearize_quadratic_system_isotropic(
    forms: Sequence[QuadraticFormGF2],
    x0_hint: Optional[np.ndarray] = None,
    seed: int = 0,
    max_dim: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Algorithm 2 (General Greedy Common-Isotropic Subspace Builder):
    Works even for FULL-RANK dense quadratic forms (where symplectic fixing alone
    would exhaust all variables!).
    Finds a common totally isotropic subspace W (w_i^T S_k w_j = 0 for all k, i, j)
    by iteratively picking a basis vector w_t from the current orthogonal complement U_t
    and adding only the <= m linear orthogonality equations (w_t^T S_k) u = 0!
    Then solves the m induced linear equations on x0 + W so ALL q_k == 0 on 2^d states!
    Expected dim(W) >= floor((n - m) / (m + 1)) even for worst-case random full-rank forms,
    and MUCH larger when S_k are sparse or low-rank!
    """
    if not forms:
        raise ValueError("Need at least one QuadraticFormGF2")
    n = forms[0].n_vars
    m = len(forms)
    rng = np.random.default_rng(seed)

    # Start with x0 = x0_hint (or zero vector; we'll solve the m affine eqs inside W at the end!)
    x_init = np.zeros(n, dtype=np.uint8) if x0_hint is None else (np.asarray(x0_hint, dtype=np.uint8).reshape(n) & 1)

    # Maintain current feasible subspace U = nullspace of ortho_eqs
    ortho_rows: List[np.ndarray] = []
    inc = IncrementalGF2Basis(n, with_rhs=False)
    W_basis: List[np.ndarray] = []
    # Also ensure picked w_t are linearly independent of previously picked W_basis
    w_inc = IncrementalGF2Basis(n, with_rhs=False)

    cap = n if max_dim is None else int(max_dim)
    for _step in range(cap):
        # Compute nullspace of current orthogonality constraints
        if ortho_rows:
            A_o = np.array(ortho_rows, dtype=np.uint8)
            U = gf2_nullspace(A_o)
        else:
            U = np.eye(n, dtype=np.uint8)

        # Filter U vectors not already in span(W_basis)
        cands = []
        for u in U:
            if w_inc.try_add_equation(u, commit=False) == "ADDED":
                cands.append(u)
        if not cands:
            break

        # Heuristic: among up to 16 candidates, pick the one whose S_k @ u adds the FEWEST new constraints!
        sample_cands = cands if len(cands) <= 16 else [cands[i] for i in rng.choice(len(cands), size=16, replace=False)]
        best_u = sample_cands[0]
        best_cost = m + 1
        for u in sample_cands:
            # Count how many rows of [S_k @ u] are genuinely new
            cost = 0
            for q in forms:
                row = (q.S.astype(np.uint32) @ u.astype(np.uint32)) & 1
                if inc.try_add_equation(row.astype(np.uint8), commit=False) == "ADDED":
                    cost += 1
            if cost < best_cost:
                best_cost = cost
                best_u = u
                if cost == 0:
                    break

        W_basis.append(best_u)
        w_inc.try_add_equation(best_u, commit=True)
        for q in forms:
            row = ((q.S.astype(np.uint32) @ best_u.astype(np.uint32)) & 1).astype(np.uint8)
            if inc.try_add_equation(row, commit=True) == "ADDED":
                ortho_rows.append(row)

    W = np.array(W_basis, dtype=np.uint8) if W_basis else np.zeros((0, n), dtype=np.uint8)
    d_iso = W.shape[0]

    # Now EVERY q_k is strictly affine on x_init + span(W)! Solve the m linear equations!
    A_lin = np.zeros((m, d_iso), dtype=np.uint8)
    b_lin = np.zeros(m, dtype=np.uint8)
    shifted = W ^ x_init[None, :] if d_iso > 0 else np.zeros((0, n), dtype=np.uint8)
    for k, q in enumerate(forms):
        c0 = q.eval_vec(x_init)
        b_lin[k] = c0
        if d_iso > 0:
            A_lin[k] = q.eval_batch(shifted) ^ c0

    sol = gf2_solve_affine(A_lin, b_lin, track_ops=True)
    if not sol["consistent"]:
        return {
            "method": "greedy_isotropic",
            "success": False,
            "n_vars": n,
            "n_forms": m,
            "isotropic_dim": d_iso,
            "final_dim": -1,
            "x0": None,
            "basis": np.zeros((0, n), dtype=np.uint8),
        }

    u0 = sol["x0"]
    x0 = (x_init ^ ((u0.astype(np.uint32) @ W.astype(np.uint32)) & 1)).astype(np.uint8) if d_iso > 0 else x_init
    basis = ((sol["basis"].astype(np.uint32) @ W.astype(np.uint32)) & 1).astype(np.uint8) if sol["nullity"] > 0 else np.zeros((0, n), dtype=np.uint8)
    ver = verify_quadratic_subspace(forms, x0, basis, spot_checks=64)
    return {
        "method": "greedy_isotropic",
        "success": bool(ver["universally_zero_on_2_to_d"]),
        "n_vars": n,
        "n_forms": m,
        "isotropic_dim": d_iso,
        "final_dim": int(basis.shape[0]),
        "x0": x0,
        "basis": basis,
        "verification": ver,
    }


# ---------------------------------------------------------------------------
# Self-Test & Hardware Benchmark Suite
# ---------------------------------------------------------------------------
def run_selftest_and_benchmarks() -> Dict[str, Any]:
    rng = np.random.default_rng(20261202)
    report: Dict[str, Any] = {}

    # 1. Single 572x572 (and 300x572) GF(2) affine solve correctness + timing + Model A op count
    for label, m_eq, n_var in (("572x572_full", 572, 572), ("250x572_connector", 250, 572)):
        A = rng.integers(0, 2, size=(m_eq, n_var), dtype=np.uint8)
        x_true = rng.integers(0, 2, size=n_var, dtype=np.uint8)
        b = ((A.astype(np.uint32) @ x_true.astype(np.uint32)) & 1).astype(np.uint8)

        # Warmup + 5 timed reps
        _ = gf2_solve_affine(A, b, track_ops=True)
        t0 = time.perf_counter()
        reps = 5
        for _ in range(reps):
            sol = gf2_solve_affine(A, b, track_ops=True)
        dt_ms = (time.perf_counter() - t0) * 1000.0 / reps

        assert sol["consistent"], f"{label} should be consistent!"
        # Verify A @ x0 == b and A @ basis.T == 0
        assert np.array_equal((A.astype(np.uint32) @ sol["x0"].astype(np.uint32)) & 1, b)
        if sol["nullity"] > 0:
            assert not np.any((A.astype(np.uint32) @ sol["basis"].T.astype(np.uint32)) & 1)

        report[f"cpu_gf2_{label}"] = {
            "time_ms": round(dt_ms, 3),
            "rank": sol["rank"],
            "nullity": sol["nullity"],
            "word64_xors": sol["word64_xors"],
            "model_a_evals_6r": round(sol["model_a_evals_6r"], 2),
            "model_a_log2_evals_6r": round(math.log2(max(sol["model_a_evals_6r"], 1e-9)), 3),
            "verified": True,
        }

    # 2. GPU Batch GF(2) RREF benchmark: 256 independent 300x572 systems simultaneously on RTX 3060 Ti!
    batch_n = 256
    m_b, n_b = 300, 572
    A_batch = rng.integers(0, 2, size=(batch_n, m_b, n_b), dtype=np.uint8)
    packed_list = [pack_bits_u64(A_batch[i])[0] for i in range(batch_n)]
    packed_3d = np.stack(packed_list, axis=0)
    # Warmup
    _, _ = gpu_gf2_batch_rref_packed(packed_3d[:8], max_pivot_col=n_b)
    t0 = time.perf_counter()
    gpu_rref, gpu_ranks = gpu_gf2_batch_rref_packed(packed_3d, max_pivot_col=n_b)
    gpu_ms = (time.perf_counter() - t0) * 1000.0
    # Verify first 8 matrices bit-for-bit against CPU RREF
    for i in range(8):
        cpu_r, cpu_pivs, _ = gf2_rref_packed(packed_3d[i], n_b, in_place=False)
        assert len(cpu_pivs) == int(gpu_ranks[i]), f"GPU rank mismatch at {i}"
        assert np.array_equal(cpu_r, gpu_rref[i]), f"GPU RREF matrix mismatch at {i}"
    report["gpu_gf2_batch_256x_300x572"] = {
        "batch_size": batch_n,
        "total_time_ms": round(gpu_ms, 3),
        "per_system_ms": round(gpu_ms / batch_n, 4),
        "systems_per_sec": round(batch_n / (gpu_ms / 1000.0), 1),
        "verified_against_cpu": True,
    }

    # 3. Quadratic System Linearization Test (simulating k3=7 Keccak chi_2 equations in n=200 free variables!)
    # Each equation is a sum of 5 quadratic pairs (realistic sparse Keccak chi_1 -> B_2 structure)
    n_q = 200
    m_q = 7
    forms_sparse = []
    # Shared pool of 25 linear forms (simulating shared active chi_1 S-boxes)
    pool_vecs = rng.integers(0, 2, size=(25, n_q), dtype=np.uint8)
    for k in range(m_q):
        pairs = []
        for _ in range(4):
            ia, ib = rng.choice(25, size=2, replace=False)
            pairs.append((pool_vecs[ia], int(rng.integers(0, 2)), pool_vecs[ib], int(rng.integers(0, 2))))
        lin = rng.integers(0, 2, size=n_q, dtype=np.uint8)
        forms_sparse.append(QuadraticFormGF2.from_bilinear_pairs(n_q, pairs, lin=lin, const=int(rng.integers(0, 2))))

    t0 = time.perf_counter()
    symp_res = linearize_quadratic_system_symplectic(forms_sparse, seed=42)
    symp_ms = (time.perf_counter() - t0) * 1000.0
    assert symp_res["success"] and symp_res["verification"]["universally_zero_on_2_to_d"]

    t0 = time.perf_counter()
    iso_res = linearize_quadratic_system_isotropic(forms_sparse, seed=42, max_dim=140)
    iso_ms = (time.perf_counter() - t0) * 1000.0
    assert iso_res["success"] and iso_res["verification"]["universally_zero_on_2_to_d"]

    report["quadratic_k3_7eq_200var_symplectic"] = {
        "time_ms": round(symp_ms, 2),
        "n_vars": n_q,
        "n_forms": m_q,
        "form_half_ranks": symp_res["form_half_ranks"],
        "linearization_constraints": symp_res["linearization_constraints"],
        "final_dim": symp_res["final_dim"],
        "universally_verified_on_2_to_d": symp_res["verification"]["universally_zero_on_2_to_d"],
    }
    report["quadratic_k3_7eq_200var_isotropic"] = {
        "time_ms": round(iso_ms, 2),
        "n_vars": n_q,
        "n_forms": m_q,
        "isotropic_dim": iso_res["isotropic_dim"],
        "final_dim": iso_res["final_dim"],
        "universally_verified_on_2_to_d": iso_res["verification"]["universally_zero_on_2_to_d"],
    }

    # 4. Affine subspace intersection check
    x0a = symp_res["x0"]
    Ba = symp_res["basis"]
    inter = gf2_subspace_intersection(x0a, Ba[:20], x0a ^ Ba[0], Ba[:15])
    assert inter["nonempty"] and inter["dim"] == 15
    report["subspace_intersection_verified"] = True

    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fast Packed-uint64 GF(2) Linear Algebra & Quadratic Linearizer")
    parser.add_argument("--bench", action="store_true", help="Run self-tests and benchmarks")
    args = parser.parse_args()
    print(json.dumps(run_selftest_and_benchmarks(), indent=2))
