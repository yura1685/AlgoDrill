N, K = map(int, input().split())
C = list(map(int, input().split()))
best = None
for S in range(1 << N):
    ok = all(any(S >> j & 1 for j in range(i, i + K)) for i in range(N - K + 1))
    if ok:
        c = sum(C[j] for j in range(N) if S >> j & 1)
        best = c if best is None else min(best, c)
print(best)
