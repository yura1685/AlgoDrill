N, M = map(int, input().split())
adj = [set() for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    adj[u].add(v)
    adj[v].add(u)
cnt = 0
for a in range(1, N + 1):
    for b in range(a + 1, N + 1):
        if b in adj[a]:
            for c in range(b + 1, N + 1):
                if c in adj[a] and c in adj[b]:
                    cnt += 1
print(cnt)
