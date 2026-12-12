N, M, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
P = [tuple(map(int, input().split())) for _ in range(M)]
R = [tuple(map(int, input().split())) for _ in range(K)]
best = None
for m in range(1 << N):  # ビットが立っていれば方式 B
    if any(not (m >> (x - 1)) & 1 and (m >> (y - 1)) & 1 for x, y in R):
        continue
    s = sum(B[i] if (m >> i) & 1 else A[i] for i in range(N))
    s -= sum(c for x, y, c in P if ((m >> (x - 1)) ^ (m >> (y - 1))) & 1)
    if best is None or s > best:
        best = s
print(best)
