from math import gcd

MOD = 998244353
N = int(input())
r, m = 0, 1  # x ≡ r (mod m)
ok = True
for _ in range(N):
    A, B, M = map(int, input().split())
    if not ok:
        continue
    # A x ≡ B (mod M) を x ≡ b (mod M') に直す
    g = gcd(A, M)
    if B % g:
        ok = False
        continue
    M2 = M // g
    b = B // g * pow(A // g, -1, M2) % M2
    # x ≡ r (mod m) と x ≡ b (mod M2) をまとめる: r + m t ≡ b (mod M2)
    g = gcd(m, M2)
    d = b - r
    if d % g:
        ok = False
        continue
    mod = M2 // g
    t = d // g % mod * pow(m // g % mod, -1, mod) % mod
    r += m * t
    m = m // g * M2
    r %= m
print(r % MOD if ok else -1)  # r は約 9000 桁になることもあるので、余りをとってから出力する
