# makefun-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hanaja0z/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hanaja0z/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for batches of grid mazes. Each maze is packed into a Python integer bitmask and searched with a bit-parallel breadth-first frontier, so one big-integer shift expands a whole BFS layer at once. It reads `/input/<id>.in` and writes one answer per maze to `/output/<id>.out`: the minimum number of 4-directional steps from `S` to `E`, or `-1` when unreachable.

## Run it

```sh
python3 main.py
```

With no `/input` batch present it reads one batch from standard input and prints the answers, which is how the public sample is checked.

## How it works

- The whole batch is split into whitespace tokens in one C-level pass.
- Each maze row is translated (`#` to `0`, anything else to `1`) and parsed
  with `int(row, 2)`, packing the grid into a single integer bitmask.
- Breadth-first search then runs bit-parallel: shifting the frontier integer
  left, right, up, and down expands every cell of a BFS layer at once, and
  edge-column masks stop the search wrapping around the sides.
- The first layer that reaches the exit bit gives the exact shortest path;
  an empty frontier means the exit is unreachable and the answer is `-1`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
