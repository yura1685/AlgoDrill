N, M, K = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
best = 1 << 60
for mask in range(1 << M):  # 光ファイバーを敷く道をすべて試す
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    cost = 0
    for i in range(M):
        if mask >> i & 1:
            u, v, w = E[i]
            parent[find(u)] = find(v)
            cost += w
    if cost < best and len({find(v) for v in range(1, K + 1)}) == 1:
        best = cost
print(best)
