# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bonzoholda/makefun-shortest-path-20261212/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bonzoholda/makefun-shortest-path-20261212/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Bounty page: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

A make.fun bounty entry: a fast exact shortest-path solver in Python.

## How it works

Grading channel: the program reads the one case file in `/input`
(`/input/<id>.in`) and writes answers to `/output/<id>.out`. With no case
file in `/input` it falls back to stdin -> stdout for hand testing.

Case format: `N M Q`, then M directed edges `u v w` (nodes 0 to N-1,
weights 0 to 10^12), then Q queries `s t`. Each answer is the exact
minimum total weight from s to t, or -1 if unreachable (s == t is 0).

Strategy: queries are grouped by source, and one Dijkstra (binary heap)
runs per distinct source, stopping as soon as every target of that source
is settled — repeated pairs and many queries from few sources cost one
search, not one per query. Distances stay Python ints, so totals past
2^53 are exact. Input is parsed in one `map(int, raw.split())` pass.

## Test

```sh
printf '5 6 3\n0 1 2\n1 2 2\n0 2 10\n2 3 1\n3 4 1\n0 4 100\n0 4\n0 2\n4 0\n' | python3 main.py
# 6
# 4
# -1
```

## License

MIT — see [LICENSE](LICENSE).
