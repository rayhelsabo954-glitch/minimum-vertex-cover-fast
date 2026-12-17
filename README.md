# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rayhelsabo954-glitch/minimum-vertex-cover-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rayhelsabo954-glitch/minimum-vertex-cover-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected graphs
of up to 40 vertices, tuned for least CPU time in pure Python 3.13
(standard library only, no network).

## How it is fast

The cover size is `N` minus the size of a maximum independent set, found
over integer bitmasks:

- Each graph is split into connected components by bitmask frontier
  expansion, so disjoint unions of cycles, cliques or edges stay trivial
  instead of exponential.
- Vertices of degree at most 1 are taken into the independent set
  repeatedly (a leaf can always replace its neighbour), which dissolves
  trees, paths and sparse fringes before any branching.
- What remains is solved as a maximum clique in the complement graph with
  a bitset branch and bound: candidates are one Python `int`, a greedy
  colouring of the complement bounds each branch, and branches that cannot
  beat the best clique found are pruned.
- All numbers are parsed in one pass (`map(int, data.split())`); duplicate
  edges collapse into the adjacency bitmasks for free.

Reads the single `/input/<id>.in` file and writes `/output/<id>.out`, one
integer per graph.

## Layout

- `main.py` — the whole solver.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
