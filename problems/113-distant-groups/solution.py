MOD = 998244353
N, K, D = map(int, input().split())

# 答えは第 2 種スターリング数 S(N-D, K-D)
n, k = N - D, K - D
if k < 0:
    print(0)
else:
    fact = [1] * (k + 1)
    for i in range(1, k + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (k + 1)
    inv[k] = pow(fact[k], MOD - 2, MOD)
    for i in range(k, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    ans = 0
    for j in range(k + 1):
        t = pow(j, n, MOD) * inv[j] % MOD * inv[k - j] % MOD
        ans += -t if (k - j) % 2 else t
    print(ans % MOD)
