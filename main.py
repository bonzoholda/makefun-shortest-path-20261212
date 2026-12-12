"""Shortest Path Blitz — make.fun bounty entry.

Grading channel (per RULES.txt): read the one case file in /input
(/input/<id>.in) and write answers to /output/<id>.out; stdin/stdout are
not read in grading. When /input holds no case file, fall back to
stdin -> stdout so the solver can be tested by hand.

Case format: line "N M Q", then M lines "u v w" (directed edge,
non-negative integer weight, nodes numbered 0 to N-1), then Q lines
"s t". For each query, the exact minimum total weight from s to t as an
integer (weights up to 10^12, totals past 2^53 stay exact in Python int),
or -1 if unreachable; s == t answers 0.

Strategy: group queries by source; one Dijkstra per distinct source with
early exit once every target of that source is settled. Fast input via
map over split tokens.
"""

import os
import sys
from heapq import heappush, heappop


def solve(raw: bytes) -> str:
    data = list(map(int, raw.split()))
    if not data:
        return ""
    it = iter(data)
    n = next(it)
    m = next(it)
    q = next(it)

    graph = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        graph[u].append((v, w))

    queries = [(next(it), next(it)) for _ in range(q)]
    by_source = {}
    for idx, (s, t) in enumerate(queries):
        by_source.setdefault(s, []).append((t, idx))

    answers = [-1] * q
    inf = float("inf")
    for s, targets in by_source.items():
        wanted = {t for t, _ in targets}
        dist = [inf] * n
        dist[s] = 0
        heap = [(0, s)]
        settled = {}
        while heap and len(settled) < len(wanted):
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in wanted:
                settled[u] = d
                if len(settled) == len(wanted):
                    break
            for v, w in graph[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, idx in targets:
            if t in settled:
                answers[idx] = settled[t]
            elif dist[t] != inf:
                answers[idx] = dist[t]

    return "\n".join(map(str, answers))


def main() -> None:
    cases = []
    if os.path.isdir("/input"):
        cases = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if cases:
        name = cases[0]
        with open(os.path.join("/input", name), "rb") as fh:
            raw = fh.read()
        os.makedirs("/output", exist_ok=True)
        out_name = name[: -len(".in")] + ".out"
        with open(os.path.join("/output", out_name), "w", encoding="utf-8") as fh:
            fh.write(solve(raw))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
