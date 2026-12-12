N, M, Q = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
INF = float('inf')
for _ in range(Q):
    s, t, K = map(int, input().split())
    d = [INF] * N
    d[s - 1] = 0
    for _ in range(K):
        nd = [INF] * N
        for u, v, w in E:
            if d[u - 1] + w < nd[v - 1]:
                nd[v - 1] = d[u - 1] + w
        d = nd
    print('IMPOSSIBLE' if d[t - 1] == INF else d[t - 1])
