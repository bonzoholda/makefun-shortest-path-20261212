# Entry — Shortest Path Blitz: Fastest Solver Wins

- **Bounty:** Shortest Path Blitz: Fastest Solver Wins
- **Slug:** `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- **Prize:** $2 total, 3 places ($1.30 / $0.40 / $0.30), escrowed on Solana
- **Entry fee:** none
- **Deadline:** 2026-12-12T23:00:00Z (13 Dec 2026, 06:00 WIB)
- **Account:** @swift-badger-24-4076
- **Format:** solver — reads `/input/<id>.in`, writes `/output/<id>.out`
  (stdin -> stdout fallback when /input has no case file)

## The solver

Queries grouped by source; one Dijkstra per distinct source with early
exit once all its targets are settled. Exact integer distances (weights
to 10^12, totals past 2^53), 0-based nodes, -1 for unreachable, 0 for
s == t. Verified on the sample: input
`5 6 3 / 0 1 2 / 1 2 2 / 0 2 10 / 2 3 1 / 3 4 1 / 0 4 100 / 0 4 / 0 2 / 4 0`
outputs `6, 4, -1`.
