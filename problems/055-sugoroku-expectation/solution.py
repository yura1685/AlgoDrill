MOD = 998244353
N, M, K = map(int, input().split())
X = list(map(int, input().split())) if K > 0 else []
trap = [False] * (N + 1)
for x in X:
    trap[x] = True

# ふりだしに戻るマスが M 個以上連続していたらゴールできない
run = 0
for i in range(1, N):
    run = run + 1 if trap[i] else 0
    if run >= M:
        print(-1)
        exit()

inv = pow(M, MOD - 2, MOD)
# SA[i] = Σ_{j ≥ i} A'_j, SB[i] = Σ_{j ≥ i} B'_j（j ≥ N は 0）
SA = [0] * (N + M + 2)
SB = [0] * (N + M + 2)
for i in range(N - 1, -1, -1):
    if trap[i]:
        a, b = 0, 1
    else:
        a = (1 + (SA[i + 1] - SA[i + M + 1]) * inv) % MOD
        b = (SB[i + 1] - SB[i + M + 1]) * inv % MOD
    SA[i] = (SA[i + 1] + a) % MOD
    SB[i] = (SB[i + 1] + b) % MOD
A0 = (SA[0] - SA[1]) % MOD
B0 = (SB[0] - SB[1]) % MOD
print(A0 * pow(1 - B0, MOD - 2, MOD) % MOD)
