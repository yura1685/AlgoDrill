MOD = 998244353
K, M = map(int, input().split())
A = list(map(int, input().split()))

B = 18
f = [0] * (1 << B)
for a in A:
    f[a] = 1

# 高速アダマール変換
for i in range(B):
    h = 1 << i
    for s in range(0, 1 << B, 2 * h):
        for j in range(s, s + h):
            p, q = f[j], f[j + h]
            f[j], f[j + h] = p + q, p - q

# 逆変換の 0 番目の値は、K 乗したものの合計を 2^B で割ったもの
total = 0
for x in f:
    total += pow(x % MOD, K, MOD)
print(total * pow(1 << B, MOD - 2, MOD) % MOD)
