# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shelbyxxx1/road-networks-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shelbyxxx1/road-networks-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra in a single `main.py` (Python 3.13, standard
library only). For each map it reports how many nodes are reachable
from the dispatch hubs and the sum of their shortest distances.

Reads `<id>.in` from `MAKEFUN_INPUT_DIR` (fallback `/input`) and
writes `<id>.out` to `MAKEFUN_OUTPUT_DIR` (fallback `/output`).

Speed notes: whole-file token parsing via `map(int, data.split())`,
stride-sliced edge columns, per-node adjacency lists built on demand
for sparse maps, and heap entries packed into single integers
`(distance << 13) | node` to avoid tuple churn in the hot loop.
