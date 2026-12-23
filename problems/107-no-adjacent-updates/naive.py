N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    p, x = map(int, input().split())
    A[p - 1] = x
    best = 0
    for mask in range(1 << N):
        if mask & (mask >> 1):
            continue
        best = max(best, sum(A[i] for i in range(N) if mask >> i & 1))
    print(best)
