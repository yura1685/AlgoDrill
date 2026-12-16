import heapq

N, M, Q = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u - 1].append((v - 1, w))
    adj[v - 1].append((u - 1, w))
for _ in range(Q):
    a, b, c = map(int, input().split())
    adj[a - 1].append((b - 1, c))
    adj[b - 1].append((a - 1, c))
    tot = 0
    for s in range(N):
        dist = [None] * N
        h = [(0, s)]
        while h:
            dd, v = heapq.heappop(h)
            if dist[v] is not None:
                continue
            dist[v] = dd
            for w, cc in adj[v]:
                if dist[w] is None:
                    heapq.heappush(h, (dd + cc, w))
        tot += sum(dist[t] for t in range(s + 1, N))
    print(tot)
