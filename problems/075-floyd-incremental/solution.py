N, M, Q = map(int, input().split())
INF = 1 << 62
d = [[INF] * N for _ in range(N)]
for i in range(N):
    d[i][i] = 0
for _ in range(M):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    if w < d[u][v]:
        d[u][v] = d[v][u] = w

# ワーシャル-フロイド法（行ごとにまとめて更新）
for k in range(N):
    dk = d[k]
    for s in range(N):
        dsk = d[s][k]
        if dsk == INF:
            continue
        d[s] = [x if x < dsk + y else dsk + y for x, y in zip(d[s], dk)]

out = []
for _ in range(Q):
    a, b, c = map(int, input().split())
    a -= 1
    b -= 1
    da = d[a][:]  # 追加前の a からの距離
    db = d[b][:]
    for s in range(N):
        x = da[s] + c  # s -> a -> b -> t
        y = db[s] + c  # s -> b -> a -> t
        d[s] = [min(p, x + q, y + r) for p, q, r in zip(d[s], db, da)]
    out.append(sum(sum(row) for row in d) // 2)
print('\n'.join(map(str, out)))
