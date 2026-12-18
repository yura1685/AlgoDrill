N, M = map(int, input().split())
E = []
for _ in range(M):
    u, v, w = map(int, input().split())
    E.append((u - 1, v - 1, w))  # x_v - x_u <= w は、辺 u -> v（長さ w）

# 1. 負閉路の検出（すべての頂点への長さ 0 の辺を持つ仮想的な始点から Bellman-Ford）
d = [0] * N
negative = True
for _ in range(N):
    updated = False
    for u, v, w in E:
        if d[u] + w < d[v]:
            d[v] = d[u] + w
            updated = True
    if not updated:
        negative = False
        break

if negative:
    print('IMPOSSIBLE')
else:
    # 2. 杭 1 からの最短距離（負閉路はないので N-1 回で収束する）
    INF = float('inf')
    dist = [INF] * N
    dist[0] = 0
    for _ in range(N - 1):
        updated = False
        for u, v, w in E:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break
    print('INFINITY' if dist[N - 1] == INF else dist[N - 1])
