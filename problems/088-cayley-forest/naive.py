from itertools import product

N, M = map(int, input().split())
need = set()
for _ in range(M):
    u, v = map(int, input().split())
    need.add((u, v))


def decode(seq):
    # Prüfer 列から木の辺集合を復元する
    deg = [1] * (N + 1)
    for x in seq:
        deg[x] += 1
    edges = set()
    for x in seq:
        leaf = min(v for v in range(1, N + 1) if deg[v] == 1)
        edges.add((min(leaf, x), max(leaf, x)))
        deg[leaf] -= 1
        deg[x] -= 1
    a, b = [v for v in range(1, N + 1) if deg[v] == 1]
    edges.add((a, b))
    return edges


if N == 1:
    print(1)
else:
    cnt = 0
    for seq in product(range(1, N + 1), repeat=N - 2):
        if need <= decode(seq):
            cnt += 1
    print(cnt % 998244353)
