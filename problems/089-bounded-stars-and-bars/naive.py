N, S, L, R = map(int, input().split())
dp = [0] * (S + 1)
dp[0] = 1
for _ in range(N):
    ndp = [0] * (S + 1)
    for s in range(S + 1):
        if dp[s]:
            for x in range(L, min(R, S - s) + 1):
                ndp[s + x] += dp[s]
    dp = ndp
print(dp[S] % 998244353)
