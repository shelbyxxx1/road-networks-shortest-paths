"""Multi-source Dijkstra over up to 32 directed road maps.

Reads every ``<id>.in`` in the input directory (MAKEFUN_INPUT_DIR or
/input) and writes ``<id>.out`` in the output directory
(MAKEFUN_OUTPUT_DIR or /output): one line per map with the reachable
node count and the sum of shortest distances from the nearest hub.

CPU is the ranking, so the hot paths avoid tuple churn: heap entries
are single ints ``(distance << 13) | node`` (nodes stay below 8192),
edges are ``(target, weight)`` pairs in per-node lists, and sparse
maps build those lists on demand instead of allocating one per node.
"""

from heapq import heappop, heappush
from os import environ, listdir


def solve_file(data):
    nums = list(map(int, data.split()))
    pos = 1
    lines = []
    push = heappush
    pop = heappop
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        end = pos + 3 * m
        us = nums[pos:end:3]
        vs = nums[pos + 1:end:3]
        ws = nums[pos + 2:end:3]
        pos = end
        if m < 3 * n:
            adj = [None] * n
            for u, v, w in zip(us, vs, ws):
                lst = adj[u]
                if lst is None:
                    adj[u] = [(v, w)]
                else:
                    lst.append((v, w))
        else:
            adj = [[] for _ in range(n)]
            for u, v, w in zip(us, vs, ws):
                adj[u].append((v, w))
        dist = [1 << 62] * n
        heap = []
        for hub in hubs:
            dist[hub] = 0
            push(heap, hub)
        count = 0
        total = 0
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            lst = adj[u]
            if lst:
                for v, w in lst:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        lines.append(f"{count} {total}")
    return "\n".join(lines) + "\n"


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    for name in sorted(listdir(in_dir)):
        if name.endswith(".in"):
            with open(f"{in_dir}/{name}", "rb") as fh:
                result = solve_file(fh.read())
            with open(f"{out_dir}/{name[:-3]}.out", "w") as fh:
                fh.write(result)


main()
