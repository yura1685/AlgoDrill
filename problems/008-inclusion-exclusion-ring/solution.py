MOD = 998244353
N, M = map(int, input().split())

# 二項係数のための階乗
fact = [1] * (M + 1)
for i in range(1, M + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (M + 1)
inv[M] = pow(fact[M], MOD - 2, MOD)
for i in range(M, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

# q 色で長さ N の円環を隣接異色に塗る方法: (q-1)^N + (-1)^N (q-1)
sign_n = -1 if N % 2 else 1
ans = 0
for j in range(1, M + 1):  # j = 使ってよい色の数
    q1 = j - 1
    ring = (pow(q1, N, MOD) + sign_n * q1) % MOD
    # 包除原理: 色の部分集合の大きさ j に (-1)^(M-j) C(M, j) を掛けて足す
    term = fact[M] * inv[j] % MOD * inv[M - j] % MOD * ring % MOD
    if (M - j) % 2:
        ans -= term
    else:
        ans += term
print(ans % MOD)
