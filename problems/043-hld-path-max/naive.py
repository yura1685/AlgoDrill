N, Q = map(int, input().split())
H = list(map(int, input().split()))
adj = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)
for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        H[a - 1] = b
    else:
        # u から BFS して v までのパスを復元
        u, v = a - 1, b - 1
        par = [-2] * N
        par[u] = -1
        q = [u]
        for x in q:
            for y in adj[x]:
                if par[y] == -2:
                    par[y] = x
                    q.append(y)
        res = 0
        x = v
        while x != -1:
            res = max(res, H[x])
            x = par[x]
        print(res)
