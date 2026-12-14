N = int(input())
A = list(map(int, input().split()))
S = [0] * (N + 1)
for i, a in enumerate(A):
    S[i + 1] = S[i] + a

# dp[i][j]: 区間 [i, j) を 1 つにまとめる最小コスト（半開区間）
# opt[i][j]: そのときの最適な分割位置（最小のもの）
INF = float('inf')
dp = [[0] * (N + 1) for _ in range(N + 1)]
opt = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(N):
    opt[i][i + 1] = i + 1
for length in range(2, N + 1):
    for i in range(N - length + 1):
        j = i + length
        dpi = dp[i]
        best = INF
        bk = -1
        # Knuth-Yao の高速化: opt[i][j-1] <= opt[i][j] <= opt[i+1][j]
        for k in range(opt[i][j - 1], min(opt[i + 1][j], j - 1) + 1):
            c = dpi[k] + dp[k][j]
            if c < best:
                best = c
                bk = k
        dpi[j] = best + S[j] - S[i]
        opt[i][j] = bk
print(dp[0][N])
