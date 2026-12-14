from heapq import heappush, heappop

N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]


def dist(skip):
    G = [[] for _ in range(N)]
    for i, (u, v, w) in enumerate(E):
        if i != skip:
            G[u - 1].append((v - 1, w))
            G[v - 1].append((u - 1, w))
    d = [float('inf')] * N
    d[0] = 0
    pq = [(0, 0)]
    while pq:
        dv, v = heappop(pq)
        if dv > d[v]:
            continue
        for x, c in G[v]:
            if dv + c < d[x]:
                d[x] = dv + c
                heappush(pq, (d[x], x))
    return d[N - 1]


base = dist(-1)
ans = [i + 1 for i in range(M) if dist(i) != base]
print(len(ans))
print(*ans)
