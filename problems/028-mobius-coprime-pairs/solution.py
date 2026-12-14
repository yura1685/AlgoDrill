from itertools import accumulate

Q = int(input())
qs = [tuple(map(int, input().split())) for _ in range(Q)]
L = max(max(n, m) for n, m, k in qs)

# メビウス関数をふるいで求める
mu = [1] * (L + 1)
is_p = [True] * (L + 1)
for p in range(2, L + 1):
    if is_p[p]:
        is_p[p * p::p] = [False] * len(range(p * p, L + 1, p))
        mu[p::p] = [-x for x in mu[p::p]]
        mu[p * p::p * p] = [0] * len(range(p * p, L + 1, p * p))
mu[0] = 0
S = list(accumulate(mu))  # S[x] = μ(1) + ... + μ(x)

out = []
for n, m, k in qs:
    # gcd(a, b) = k  <=>  a = k a', b = k b', gcd(a', b') = 1
    n //= k
    m //= k
    if n > m:
        n, m = m, n
    # Σ_{d} μ(d) (n // d)(m // d) を、商 (n // d, m // d) が一定の区間ごとにまとめて計算する
    res = 0
    d = 1
    while d <= n:
        qn = n // d
        qm = m // d
        e = min(n // qn, m // qm)
        res += (S[e] - S[d - 1]) * qn * qm
        d = e + 1
    out.append(res)
print('\n'.join(map(str, out)))
