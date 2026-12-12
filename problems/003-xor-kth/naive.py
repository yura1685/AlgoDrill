N, Q = map(int, input().split())
A = list(map(int, input().split()))
vals = []
for m in range(1 << N):
    x = 0
    for i in range(N):
        if (m >> i) & 1:
            x ^= A[i]
    vals.append(x)
vals.sort()
for _ in range(Q):
    print(vals[int(input()) - 1])
