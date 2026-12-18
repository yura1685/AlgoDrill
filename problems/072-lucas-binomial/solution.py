p, T = map(int, input().split())
fact = [1] * p
for i in range(1, p):
    fact[i] = fact[i - 1] * i % p
inv = [1] * p
inv[p - 1] = pow(fact[p - 1], p - 2, p)
for i in range(p - 1, 0, -1):
    inv[i - 1] = inv[i] * i % p

out = []
for _ in range(T):
    N, K = map(int, input().split())
    c = 1 if K <= N else 0
    cnt = 1
    n, k = N, K
    while n or k:
        n, a = divmod(n, p)
        k, b = divmod(k, p)
        cnt *= a + 1
        if c:
            if b > a:
                c = 0
            else:
                c = c * fact[a] % p * inv[b] % p * inv[a - b] % p
    out.append(f'{c} {cnt}')
print('\n'.join(out))
