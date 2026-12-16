# ベルマン-フォード風の緩和を収束するまで繰り返す（状態は同じだが別の実装）
N, M, K = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
INF = float('inf')
dist = [[INF] * (K + 1) for _ in range(N + 1)]
dist[1][0] = 0
changed = True
while changed:
    changed = False
    for u, v, c in E:
        for a, b in ((u, v), (v, u)):
            for k in range(K + 1):
                if dist[a][k] == INF:
                    continue
                if dist[a][k] + c < dist[b][k]:
                    dist[b][k] = dist[a][k] + c
                    changed = True
                if k < K and dist[a][k] + c // 2 < dist[b][k + 1]:
                    dist[b][k + 1] = dist[a][k] + c // 2
                    changed = True
ans = min(dist[N])
print(ans if ans < INF else -1)
