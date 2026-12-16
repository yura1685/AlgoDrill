N, W = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
best = 0
for S in range(1 << N):
    v = w = 0
    for i in range(N):
        if S >> i & 1:
            v += items[i][0]
            w += items[i][1]
    if w <= W:
        best = max(best, v)
print(best)
