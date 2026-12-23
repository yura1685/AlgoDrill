N, M, K = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]

# cnt[t][v] : 町 1 から町 v までの長さ t の道のりの個数
LIMIT = N * K * max(w for u, v, w in edges) + 1
cnt = [[0] * (N + 1) for _ in range(LIMIT + 1)]
cnt[0][1] = 1
ans = []
for t in range(LIMIT + 1):
    for u, v, w in edges:
        if t >= w:
            cnt[t][v] += cnt[t - w][u]
    ans += [t] * min(K, cnt[t][N])
ans = ans[:K]
ans += [-1] * (K - len(ans))
print(*ans, sep='\n')
