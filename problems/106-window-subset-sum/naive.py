N, S = map(int, input().split())
A = list(map(int, input().split()))
best = N + 1
for l in range(N):
    sums = {0}
    for r in range(l, N):
        sums |= {s + A[r] for s in sums}
        if S in sums:
            best = min(best, r - l + 1)
print(best if best <= N else -1)
