H, W = map(int, input().split())
C = [input() for _ in range(H)]
paths = []


def dfs(i, j, cells):
    if (i, j) == (H - 1, W - 1):
        paths.append(frozenset(cells[1:-1]))
        return
    for di, dj in ((0, 1), (1, 0)):
        a, b = i + di, j + dj
        if a < H and b < W and C[a][b] == '.':
            cells.append((a, b))
            dfs(a, b, cells)
            cells.pop()


dfs(0, 0, [(0, 0)])
cnt = 0
for x in range(len(paths)):
    for y in range(x + 1, len(paths)):
        if not (paths[x] & paths[y]):
            cnt += 1
print(cnt % 998244353)
