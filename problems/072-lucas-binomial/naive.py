from math import comb

p, T = map(int, input().split())
for _ in range(T):
    N, K = map(int, input().split())
    c = comb(N, K) % p if K <= N else 0
    print(c, sum(1 for k in range(N + 1) if comb(N, k) % p))
