"""32 Road Networks: Fastest Python Shortest Paths.

Multi-source Dijkstra per map, tuned for least CPU:
- The whole input is parsed in one C-speed pass (map(int, split)).
- Each road is packed into one int (target << 20 | weight; weights
  are at most 1,000,000 < 2**20), so adjacency lists hold plain
  ints and the inner loop decodes with a shift and a mask.
- Heap entries are also single ints (distance << 13 | node; at most
  5,000 nodes < 2**13), so heapq compares ints, never tuples.
- No imports beyond heapq/os: every import is recompiled per run in
  the read-only sandbox, so the import list is part of the timing.
Answers: per map, reachable count and distance sum, one line each.
"""
import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nums[pos]
            adj[u].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        push = heappush
        pop = heappop
        while heap:
            cur = pop(heap)
            d = cur >> 13
            u = cur & 8191
            if d != dist[u]:
                continue
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        reach = 0
        total = 0
        for d in dist:
            if d != INF:
                reach += 1
                total += d
        out.append(f"{reach} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
