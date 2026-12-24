N = int(input())
A = list(map(int, input().split()))
best = [None] * (N + 1)
for mask in range(1, 1 << N):
    if mask & (mask >> 1):
        continue
    chosen = [A[i] for i in range(N) if mask >> i & 1]
    k = len(chosen)
    if best[k] is None or sum(chosen) > best[k]:
        best[k] = sum(chosen)
for k in range(1, (N + 1) // 2 + 1):
    print(best[k])
