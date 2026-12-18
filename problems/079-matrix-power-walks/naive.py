MOD = 10**9 + 7
N, K = map(int, input().split())
G = [list(map(int, input().split())) for _ in range(N)]
x = [1] + [0] * (N - 1)
for _ in range(K):
    x = [sum(x[u] * G[u][v] for u in range(N)) % MOD for v in range(N)]
print(*x)
