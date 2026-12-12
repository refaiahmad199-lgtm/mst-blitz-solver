#!/usr/bin/env python3
"""Fastest exact Minimum Spanning Tree solver (Kruskal + union-find).

Reads one graph from the sole file in /input/<id>.in and writes the exact
total MST weight (or -1 if disconnected) to /output/<id>.out.
Falls back to stdin/stdout when /input is empty (local testing).
"""
import os
import sys


def solve(data):
    """Return total MST weight for graph bytes `data`, or -1 if disconnected."""
    # Fast C-level parse: map(int, ...) converts every token, then strided
    # slices + zip rebuild (w, u, v) triples without a Python-level loop.
    # Self-loops need no filtering: union-find always rejects u == v.
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return -1
    n = nums[0]
    if n <= 1:
        return 0
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Fast path: most endpoints are already roots after compression.
        ru = u if parent[u] == u else find(u)
        rv = v if parent[v] == v else find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = "/input"
    name = None
    try:
        entries = [e for e in os.listdir(in_dir)
                   if os.path.isfile(os.path.join(in_dir, e))]
    except OSError:
        entries = []
    if entries:
        entries.sort()
        name = entries[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()

    answer = str(solve(data)).encode() + b"\n"

    if name is None:
        sys.stdout.buffer.write(answer)
        return
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", stem + ".out")
    with open(out_path, "wb") as fh:
        fh.write(answer)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
