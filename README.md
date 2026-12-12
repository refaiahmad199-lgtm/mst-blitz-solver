# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/refaiahmad199-lgtm/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/refaiahmad199-lgtm/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact Minimum Spanning Tree solver built for raw speed under a ~1 second
cap (Python startup included), for graphs up to n = 50,000 nodes and
m = 100,000 edges with weights up to 2^62 − 1.

## Algorithm

Kruskal's algorithm with three speed-focused choices:

1. **C-level parsing** — the whole input is read as bytes and converted with
   `map(int, data.split())`; strided list slices plus `zip` then rebuild the
   `(w, u, v)` edge triples without any Python-level per-edge loop.
   Self-loops need no filtering because union-find always rejects `u == v`.
2. **Tuple sort** — edges are `(weight, u, v)` tuples, so the built-in
   Timsort orders them by weight directly; with m ≤ 100,000 this beats a
   heap-based Prim in Python even on dense inputs, and equal weights need
   no special handling.
3. **Union-find with union by size and iterative path compression**, plus a
   fast path that skips the `find` call when an endpoint is already a root.
   The scan stops as soon as n − 1 edges are taken (early exit), so sparse
   and well-connected graphs never touch the heavy tail of the edge list.

Weights are Python big integers, so the total is exact for any weight in
range. A graph with n = 1 has MST weight 0; if fewer than n − 1 edges can
be taken, the graph is disconnected and the answer is `-1`.

## I/O contract

- Input: the sole file `/input/<id>.in` — first line `n m`, then m lines
  `u v w` (0-based node ids). When `/input` is empty the solver reads stdin
  instead (for local testing).
- Output: `/output/<id>.out` (directory created if needed, mode 0644)
  containing one integer: the exact total MST weight, or `-1` if the graph
  is disconnected. In stdin mode the answer goes to stdout.

## Run

```bash
python3 main.py            # judge mode: /input/<id>.in -> /output/<id>.out
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 10\n0 2 4\n' | python3 main.py   # -> 6
```

Standard library only; deterministic; no randomness.
