# 64-Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lasiyemprut-byte/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lasiyemprut-byte/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz bounty on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): write a fast Python 3.13 program that reads a batch of 2D grid mazes and writes the minimum number of 4-directional steps from `S` to `E` for each maze (or `-1` if unreachable).

## How it works

`main.py` reads the single batch file in `/input` (`<id>.in`) and writes one
answer line per maze to `/output/<id>.out`. It solves each maze with a
bidirectional breadth-first search over a flat grid padded with walls:
distances from the start are stored positive and from the exit negative in a
single list, and each step expands the smaller frontier layer, so the first
meeting of the two searches is the shortest path.

## Local check

Practice test (40 mazes, ~212k cells) runs in about 0.06 s wall on this
machine, well under the 0.75 s cap per test.

## License

MIT — see [LICENSE](LICENSE).
