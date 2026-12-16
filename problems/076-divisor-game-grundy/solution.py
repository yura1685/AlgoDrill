from math import isqrt

N = int(input())
A = list(map(int, input().split()))
MX = max(A)

# 最小素因数（sqrt(MX) 以下の素数で割り切れないものは 0 のまま = 素数か 1）
R = isqrt(MX)
small = [True] * (R + 1)
primes = []
for i in range(2, R + 1):
    if small[i]:
        primes.append(i)
        for j in range(i * i, R + 1, i):
            small[j] = False
spf = [0] * (MX + 1)
for p in reversed(primes):  # 小さい素数で後から上書きする
    spf[p * p::p] = [p] * len(range(p * p, MX + 1, p))


def exponents(x):
    es = []
    while x > 1:
        p = spf[x] or x
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        es.append(e)
    return es


E = [exponents(a) for a in A]
g = [sum(es) for es in E]  # Grundy 数 = 素因数の個数（重複込み）
G = 0
for x in g:
    G ^= x

ans = 0
if G:
    for es, gi in zip(E, g):
        t = G ^ gi
        if t >= gi:
            continue
        # Ω(d) = t となる約数 d の個数 = Π (1 + y + ... + y^e) の y^t の係数
        poly = [1]
        for e in es:
            new = [0] * (len(poly) + e)
            for i, c in enumerate(poly):
                for k in range(e + 1):
                    new[i + k] += c
            poly = new
        ans += poly[t]
print(ans)
