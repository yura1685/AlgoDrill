from itertools import permutations

N, L = map(int, input().split())
X = list(map(int, input().split()))
ans = 0
for p in permutations(X):
    if sum(abs(p[i] - p[i + 1]) for i in range(N - 1)) == L:
        ans += 1
print(ans % 998244353)
