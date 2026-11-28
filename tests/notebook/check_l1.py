"""Check the printed Dijkstra, Gosper and combinadic snippets independently."""
from itertools import combinations
from math import comb, inf
from random import Random

from check_lis import listing, main as check_lis


def load(label):
    namespace = {}
    exec(compile(listing(label), label, "exec"), namespace)
    return namespace


def check_dijkstra():
    dijkstra = load("l1:dijkstra:python")["dijkstra"]
    rng = Random(2701)
    cases = [
        [[]],
        [[], [], []],
        [[(1, 10), (1, 2), (2, 1)], [(3, 0)], [(1, 0)], []],
        [[(0, 0), (1, 0)], [(0, 0)], []],
    ]
    for n in range(1, 10):
        for _ in range(30):
            adj = [[] for _ in range(n)]
            for _ in range(rng.randrange(2 * n * n + 1)):
                adj[rng.randrange(n)].append((rng.randrange(n), rng.randrange(15)))
            cases.append(adj)
    for adj in cases:
        original = [row[:] for row in adj]
        n = len(adj)
        want = [[inf] * n for _ in range(n)]
        for u, row in enumerate(adj):
            want[u][u] = 0
            for v, w in row:
                want[u][v] = min(want[u][v], w)
        for k in range(n):
            for u in range(n):
                for v in range(n):
                    want[u][v] = min(want[u][v], want[u][k] + want[k][v])
        for s in range(n):
            assert dijkstra(adj, s) == want[s], (adj, s)
        assert adj == original, "Dijkstra modified its input"
    print(f"Dijkstra: {len(cases)} graphs, every source matched Floyd-Warshall")


def check_combinations():
    namespace = load("l1:gosper:python")
    next_mask, masks = namespace["next_mask"], namespace["masks"]
    rank = load("l1:rank:python")["mask_rank"]
    cases = [(n, k) for n in range(13) for k in range(n + 1)]
    cases += [(130, k) for k in (0, 1, 2, 128, 129, 130)]
    count = 0
    for n, k in cases:
        want = sorted(sum(1 << p for p in positions)
                      for positions in combinations(range(n), k))
        got = list(masks(n, k))
        assert got == want, (n, k)
        assert len(got) == comb(n, k)
        for i, x in enumerate(got):
            assert rank(x) == i, (n, k, x, i)
            for modulus in (2, 3, 4, 6, 7):
                assert rank(x) % modulus == i % modulus
            if x:
                following = next_mask(x)
                assert following == got[i + 1] if i + 1 < len(got) else following >= 1 << n
        count += len(got)
    assert [f"{x:04b}" for x in masks(4, 3)] == ["0111", "1011", "1101", "1110"]
    print(f"Gosper/rank: {count} masks matched sorted combinations, including 130-bit masks")


if __name__ == "__main__":
    check_lis()
    check_dijkstra()
    check_combinations()
