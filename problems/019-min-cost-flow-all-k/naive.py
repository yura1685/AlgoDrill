H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
NEG = None
dp = {0: 0}
for i in range(H):
    nd = dict(dp)
    for mask, s in dp.items():
        for j in range(W):
            if not mask >> j & 1:
                m2 = mask | 1 << j
                v = s + A[i][j]
                if m2 not in nd or v > nd[m2]:
                    nd[m2] = v
    dp = nd
for k in range(1, min(H, W) + 1):
    print(max(s for m, s in dp.items() if bin(m).count('1') == k))
