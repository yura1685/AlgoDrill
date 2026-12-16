N, C = map(int, input().split())
X = list(map(int, input().split()))
dp = [0] + [None] * N
for i in range(1, N + 1):
    dp[i] = min(dp[j] + (X[i - 1] - X[j]) ** 2 + C for j in range(i))
print(dp[N])
