# shortest-path-blitz-20261211

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Szk1309987995-web/shortest-path-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Szk1309987995-web/shortest-path-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact shortest-path solver in pure Python 3.13: Dijkstra once per distinct query source, stopping as soon as that source's targets are all settled.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=75k23xv8&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

## Approach

`main.py` (Python 3.13, standard library only) solves one case per run:
it reads the single case file from `/input/<id>.in` and writes the answers
to `/output/<id>.out`.

- Group queries by source and deduplicate identical `(s, t)` pairs.
- Run Dijkstra (heapq) once per distinct source, stopping as soon as that
  source's distinct targets are all settled.
- Distances are exact Python ints (answers can exceed 2^53).
- Per-source state uses a generation stamp instead of O(N) resets; input
  is parsed in one pass from the raw bytes.
- Zero weights, parallel edges, self-loops, `s == t`, and unreachable
  targets (`-1`) are all handled.
