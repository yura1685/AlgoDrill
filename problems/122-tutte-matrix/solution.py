import random

MOD = 998244353
N, M = map(int, input().split())
# Tutte 行列の変数に乱数を入れたもの
T = [[0] * N for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    x = random.randrange(1, MOD)
    T[u - 1][v - 1] = x
    T[v - 1][u - 1] = MOD - x

# ガウスの消去法で階数を求める
rank = 0
for c in range(N):
    p = rank
    while p < N and T[p][c] == 0:
        p += 1
    if p == N:
        continue
    T[rank], T[p] = T[p], T[rank]
    pivot = T[rank]
    inv = pow(pivot[c], MOD - 2, MOD)
    for i in range(rank + 1, N):
        row = T[i]
        if row[c]:
            k = row[c] * inv % MOD
            for j in range(c, N):
                row[j] = (row[j] - k * pivot[j]) % MOD
    rank += 1
print(rank // 2)
