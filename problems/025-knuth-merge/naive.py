from functools import lru_cache

N = int(input())
A = list(map(int, input().split()))
S = [0] * (N + 1)
for i, a in enumerate(A):
    S[i + 1] = S[i] + a


@lru_cache(None)
def f(i, j):
    if j - i == 1:
        return 0
    return min(f(i, k) + f(k, j) for k in range(i + 1, j)) + S[j] - S[i]


print(f(0, N))
