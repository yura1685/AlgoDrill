MOD = 998244353
T = int(input())
cases = [input().split() for _ in range(T)]
M = 2 * max(int(n) for n, _ in cases) + 2
fact = [1] * (M + 1)
for i in range(1, M + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (M + 1)
inv[M] = pow(fact[M], MOD - 2, MOD)
for i in range(M, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv[k] % MOD * inv[n - k] % MOD


out = []
for n, P in cases:
    N = int(n)
    d = 0
    ok = True
    for c in P:
        d += 1 if c == '(' else -1
        if d < 0:
            ok = False
            break
    m = 2 * N - len(P)
    if not ok or (m - d) % 2 or m < d:
        out.append(0)
        continue
    u = (m - d) // 2
    out.append((comb(m, u) - comb(m, u - 1)) % MOD)
print('\n'.join(map(str, out)))
