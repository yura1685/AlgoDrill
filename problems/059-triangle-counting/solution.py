N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
deg = [0] * (N + 1)
for u, v in E:
    deg[u] += 1
    deg[v] += 1

# (次数, 番号) が小さい方から大きい方へ向き付ける
out = [set() for _ in range(N + 1)]
for u, v in E:
    if (deg[u], u) < (deg[v], v):
        out[u].add(v)
    else:
        out[v].add(u)

# 向き付けた辺 u -> v ごとに、u と v の共通の行き先 w を数える
ans = 0
for u in range(1, N + 1):
    ou = out[u]
    for v in ou:
        ans += len(ou & out[v])
print(ans)
