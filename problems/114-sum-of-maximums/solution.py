MOD = 998244353
N, K = map(int, input().split())

# f(n) = 1^K + 2^K + ... + n^K は n の K+1 次の多項式。n = 0, 1, ..., d での値を求める
d = K + 1
y = [0] * (d + 1)
for i in range(1, d + 1):
    y[i] = (y[i - 1] + pow(i, K, MOD)) % MOD

fact = [1] * (d + 1)
for i in range(1, d + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (d + 1)
inv[d] = pow(fact[d], MOD - 2, MOD)
for i in range(d, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

# ラグランジュ補間で f(x) を求める（x = N-1）
x = (N - 1) % MOD
right = [1] * (d + 2)  # right[i] = (x-i)(x-i-1)...(x-d)
for i in range(d, -1, -1):
    right[i] = right[i + 1] * (x - i) % MOD
left = 1               # x(x-1)...(x-i+1)
f = 0
for i in range(d + 1):
    t = y[i] * left % MOD * right[i + 1] % MOD * inv[i] % MOD * inv[d - i] % MOD
    f += -t if (d - i) % 2 else t
    left = left * (x - i) % MOD

print((pow(N, K + 1, MOD) - f) % MOD)
