from itertools import product

MOD = 10**9 + 7
N, K = map(int, input().split())
s1 = set()
s2 = set()
for c in product(range(K), repeat=N):
    rots = [c[i:] + c[:i] for i in range(N)]
    s1.add(min(rots))
    r = c[::-1]
    s2.add(min(rots + [r[i:] + r[:i] for i in range(N)]))
print(len(s1) % MOD, len(s2) % MOD)
