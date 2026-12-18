MOD = 998244353
N, S, L, R = map(int, input().split())

# 全員に先に L 個ずつ配ると、0 個以上 U 個以下を S' 個配る問題になる
S2 = S - N * L
U = R - L
if S2 < 0:
    print(0)
else:
    M = S2 + N
    fact = [1] * (M + 1)
    for i in range(1, M + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (M + 1)
    inv[M] = pow(fact[M], MOD - 2, MOD)
    for i in range(M, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def comb(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv[r] % MOD * inv[n - r] % MOD

    # 包除原理：上限 U を超える子どもを k 人決めて、その k 人には U+1 個ずつ先に配る
    ans = 0
    k = 0
    while k <= N and k * (U + 1) <= S2:
        t = comb(N, k) * comb(S2 - k * (U + 1) + N - 1, N - 1) % MOD
        ans += -t if k % 2 else t
        k += 1
    print(ans % MOD)
