import heapq

N, M, K = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(M):
    u, v, c = map(int, input().split())
    adj[u - 1].append((v - 1, c))
    adj[v - 1].append((u - 1, c))

# 状態 (都市 v, 使った枚数 k) を v * (K + 1) + k で表す
K1 = K + 1
INF = float('inf')
dist = [INF] * (N * K1)
dist[0] = 0
heap = [(0, 0)]
while heap:
    d, s = heapq.heappop(heap)
    if d > dist[s]:
        continue
    v, k = divmod(s, K1)
    for w, c in adj[v]:
        t = w * K1 + k
        nd = d + c
        if nd < dist[t]:
            dist[t] = nd
            heapq.heappush(heap, (nd, t))
        if k < K:
            nd = d + c // 2
            if nd < dist[t + 1]:
                dist[t + 1] = nd
                heapq.heappush(heap, (nd, t + 1))
ans = min(dist[(N - 1) * K1:N * K1])
print(ans if ans < INF else -1)
