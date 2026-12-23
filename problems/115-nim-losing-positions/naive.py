K, M = map(int, input().split())
A = list(map(int, input().split()))
dp = {0: 1}
for _ in range(K):
    new = {}
    for v in dp:
        for a in A:
            new[v ^ a] = new.get(v ^ a, 0) + dp[v]
    dp = new
print(dp.get(0, 0) % 998244353)
