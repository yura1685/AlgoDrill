from itertools import product
N, M = map(int, input().split())
c = 0
for s in product(range(M), repeat=N):
    if len(set(s)) == M and all(s[i] != s[(i + 1) % N] for i in range(N)):
        c += 1
print(c % 998244353)
