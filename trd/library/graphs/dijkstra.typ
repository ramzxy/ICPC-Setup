= Dijkstra

Shortest distances from `s`. Weights $>= 0$; vertices $0, dots, n-1$.
`adj[u]` contains `(v, weight)` pairs.
Time $O(n + m log(m+1))$, extra space $O(n+m)$;
$n$ vertices and $m$ adjacency entries.

```python
from heapq import heappush, heappop
from math import inf

def dijkstra(adj, s):
    dist = [inf] * len(adj)
    dist[s] = 0
    heap = [(0, s)]
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return dist
```

Unreachable vertices stay `inf`. Add both directions for undirected edges.
The stale-entry check skips old, longer distances.
For a path, initialize `parent = [-1] * n` and set `parent[v] = u`
when improving `dist[v]`. Follow parents from a reachable target, then reverse.
