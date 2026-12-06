"""Solution script for gpu_matmul.py. The product, every partial sum, and the memory-read counts.

Question: How does a GPU compute C = A x B for two 4x4 matrices?
Three ways are simulated here and the scene replays them:
  1. one CPU core: 16 cells, one after the other;
  2. 16 GPU threads, one per cell of C, stepping k = 0..3 together (a warp runs in lockstep);
  3. the same threads grouped into 2x2 blocks that first copy a 2x2 tile of A and of B into
     shared memory, so each slow global-memory read is reused by two threads.
Run it directly to see the checks pass:  python gpu_matmul_solution.py
"""
import numpy as np

N, TILE = 4, 2
A = np.array([[1, 2, 0, 1], [0, 1, 3, 2], [2, 0, 1, 1], [1, 1, 2, 0]])
B = np.array([[2, 1, 0, 3], [1, 0, 2, 1], [0, 2, 1, 1], [3, 1, 1, 0]])
C = A @ B

# PARTIAL[k][i][j] = value in thread (i, j)'s accumulator after lockstep step k.
PARTIAL = np.cumsum(np.stack([np.outer(A[:, k], B[k, :]) for k in range(N)]), axis=0)
assert (PARTIAL[-1] == C).all()
# Hand-checked first cell and first row: C[0][0] = 1*2 + 2*1 + 0*0 + 1*3 = 7.
TERMS_00 = [(int(A[0, k]), int(B[k, 0])) for k in range(N)]
assert TERMS_00 == [(1, 2), (2, 1), (0, 0), (1, 3)] and C[0, 0] == 7
assert C.tolist() == [[7, 2, 5, 5], [7, 8, 7, 4], [7, 5, 2, 7], [3, 5, 4, 6]]

# --- Work counts -------------------------------------------------------------------------------
CPU_STEPS = N * N * N            # multiply-adds done one at a time on one core
GPU_STEPS = N                    # lockstep steps: all 16 threads do step k together
CELLS = N * N


def naive_reads():
    """Every thread reads its own row of A and column of B from global memory."""
    reads = 0
    for i in range(N):
        for j in range(N):
            for k in range(N):
                _ = A[i, k], B[k, j]
                reads += 2
    return reads


def tiled_reads():
    """Blocks of TILE x TILE threads. Per phase a block loads one tile of A and one of B into
    shared memory (global reads), then every thread works from shared memory only."""
    global_reads, shared_reads, out = 0, 0, np.zeros((N, N), dtype=int)
    for bi in range(0, N, TILE):
        for bj in range(0, N, TILE):
            for ph in range(0, N, TILE):
                sa = A[bi:bi + TILE, ph:ph + TILE].copy(); global_reads += TILE * TILE
                sb = B[ph:ph + TILE, bj:bj + TILE].copy(); global_reads += TILE * TILE
                for i in range(TILE):
                    for j in range(TILE):
                        for k in range(TILE):
                            out[bi + i, bj + j] += sa[i, k] * sb[k, j]
                            shared_reads += 2
    assert (out == C).all()                  # tiling changes where values are read, not the answer
    return global_reads, shared_reads


NAIVE_READS = naive_reads()
TILED_READS, SHARED_READS = tiled_reads()
READS_PER_PHASE = 2 * TILE * TILE            # one block, one phase: a tile of A plus a tile of B
PHASES = N // TILE
BLOCKS = (N // TILE) ** 2
REUSE = NAIVE_READS // TILED_READS           # each loaded value is used by this many threads

assert CPU_STEPS == 64 and GPU_STEPS == 4 and CELLS == 16
assert NAIVE_READS == 128 == 2 * N**3
assert READS_PER_PHASE == 8 and PHASES == 2 and BLOCKS == 4
assert TILED_READS == 64 == BLOCKS * PHASES * READS_PER_PHASE and SHARED_READS == 128
assert REUSE == TILE == 2

if __name__ == "__main__":
    print(C)
    print("cpu steps", CPU_STEPS, "gpu lockstep steps", GPU_STEPS)
    print("global reads: naive", NAIVE_READS, "tiled", TILED_READS, "reuse x", REUSE)
