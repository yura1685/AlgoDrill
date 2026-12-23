from heapq import heappush, heappop

N, M, K = map(int, input().split())
adj = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

times = [0] * (N + 1)  # times[v] : 町 v を取り出した回数（K 回まで）
heap = [(0, 1)]
ans = []
while heap and len(ans) < K:
    d, v = heappop(heap)
    if times[v] == K:
        continue
    times[v] += 1
    if v == N:
        ans.append(d)
    for u, w in adj[v]:
        if times[u] < K:
            heappush(heap, (d + w, u))
ans += [-1] * (K - len(ans))
print(*ans, sep='\n')
