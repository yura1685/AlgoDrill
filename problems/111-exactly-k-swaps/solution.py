MOD = 998244353
N, K = map(int, input().split())

# dp[j] : 長さ i の順列のうち、転倒数がちょうど j のものの個数
dp = [0] * (K + 1)
dp[0] = 1
for i in range(2, N + 1):
    new = [0] * (K + 1)
    s = 0  # dp[j-i+1] + ... + dp[j]
    for j in range(K + 1):
        s += dp[j]
        if j >= i:
            s -= dp[j - i]
        s %= MOD
        new[j] = s
    dp = new

# 転倒数が K 以下で、偶奇が K と等しい順列だけが作れる
print(sum(dp[j] for j in range(K % 2, K + 1, 2)) % MOD)
