N, K = map(int, input().split())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    G[u - 1].append(v - 1)
    G[v - 1].append(u - 1)
ans = 0
for s in range(N):
    d = [-1] * N
    d[s] = 0
    q = [s]
    for v in q:
        for w in G[v]:
            if d[w] < 0:
                d[w] = d[v] + 1
                q.append(w)
    ans += sum(1 for t in range(s + 1, N) if d[t] <= K)
print(ans)
