MOD = 10**9 + 7
N, K = map(int, input().split())

# N の素因数分解
fac = []
m = N
p = 2
while p * p <= m:
    if m % p == 0:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        fac.append((p, e))
    p += 1
if m > 1:
    fac.append((m, 1))

# 約数 d と φ(d) を同時に列挙する
divs = [(1, 1)]
for p, e in fac:
    nxt = []
    for d, ph in divs:
        nxt.append((d, ph))
        pk = 1
        for k in range(1, e + 1):
            pk *= p
            nxt.append((d * pk, ph * (pk - pk // p)))
    divs = nxt

# 回転: Σ_{d | N} φ(d) K^{N/d}
rot = 0
for d, ph in divs:
    rot += ph % MOD * pow(K, N // d, MOD)
rot %= MOD
ans1 = rot * pow(N, MOD - 2, MOD) % MOD

# 鏡映
if N % 2 == 1:
    ref = N * pow(K, (N + 1) // 2, MOD)
else:
    ref = N // 2 * (pow(K, N // 2 + 1, MOD) + pow(K, N // 2, MOD))
ans2 = (rot + ref) * pow(2 * N, MOD - 2, MOD) % MOD
print(ans1, ans2)
