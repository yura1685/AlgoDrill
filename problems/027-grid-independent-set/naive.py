H, W = map(int, input().split())
grid = [input() for _ in range(H)]
# 行ごとのビット DP
rows = []
for i in range(H):
    rows.append([m for m in range(1 << W)
                 if not (m & (m >> 1)) and all(grid[i][j] == '.' for j in range(W) if m >> j & 1)])
dp = {0: 0}
for i in range(H):
    nd = {}
    for m in rows[i]:
        c = bin(m).count('1')
        best = max((v for p, v in dp.items() if not (p & m)), default=None)
        if best is not None:
            nd[m] = best + c
    dp = nd
print(max(dp.values()))
