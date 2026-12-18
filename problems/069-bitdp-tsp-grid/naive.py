# (位置, 訪れたスタンプ台の集合) を状態にした BFS
from collections import deque

H, W = map(int, input().split())
C = [input() for _ in range(H)]
idx = {}
for i in range(H):
    for j in range(W):
        if C[i][j] == 'o':
            idx[(i, j)] = len(idx)
        elif C[i][j] == 'S':
            s = (i, j)
full = (1 << len(idx)) - 1
start = (s[0], s[1], 0)
dist = {start: 0}
q = deque([start])
ans = -1
while q:
    i, j, m = q.popleft()
    if C[i][j] == 'G' and m == full:
        ans = dist[(i, j, m)]
        break
    for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
        if 0 <= ni < H and 0 <= nj < W and C[ni][nj] != '#':
            nm = m | (1 << idx[(ni, nj)] if (ni, nj) in idx else 0)
            st = (ni, nj, nm)
            if st not in dist:
                dist[st] = dist[(i, j, m)] + 1
                q.append(st)
print(ans)
