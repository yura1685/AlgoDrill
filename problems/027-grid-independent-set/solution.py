from collections import deque

H, W = map(int, input().split())
grid = [input() for _ in range(H)]

# 市松模様で黒マス（i + j が偶数）と白マスに分けると、隣り合うマスは必ず色が違う → 二部グラフ
idx = [[-1] * W for _ in range(H)]
nl = nr = 0
for i in range(H):
    for j in range(W):
        if grid[i][j] == '.':
            if (i + j) % 2 == 0:
                idx[i][j] = nl
                nl += 1
            else:
                idx[i][j] = nr
                nr += 1
adj = [[] for _ in range(nl)]
for i in range(H):
    for j in range(W):
        if grid[i][j] == '.' and (i + j) % 2 == 0:
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                y, x = i + di, j + dj
                if 0 <= y < H and 0 <= x < W and grid[y][x] == '.':
                    adj[idx[i][j]].append(idx[y][x])

# Hopcroft-Karp 法で最大マッチング
INF = 1 << 30
match_l = [-1] * nl
match_r = [-1] * nr
matching = 0
while True:
    # BFS: 未マッチの左頂点からの交互路の層
    dist = [INF] * nl
    q = deque()
    for u in range(nl):
        if match_l[u] == -1:
            dist[u] = 0
            q.append(u)
    found = False
    while q:
        u = q.popleft()
        for v in adj[u]:
            w = match_r[v]
            if w == -1:
                found = True
            elif dist[w] == INF:
                dist[w] = dist[u] + 1
                q.append(w)
    if not found:
        break
    # DFS（非再帰）: 層に沿って増加路を探し、見つけたら反転する
    it = [0] * nl
    for s in range(nl):
        if match_l[s] != -1:
            continue
        path = [s]
        while path:
            u = path[-1]
            if it[u] == len(adj[u]):
                dist[u] = INF  # 行き止まり
                path.pop()
                continue
            v = adj[u][it[u]]
            it[u] += 1
            w = match_r[v]
            if w == -1:
                # 増加路が見つかった: path 上の左頂点を順に付け替える
                for k in range(len(path) - 1, -1, -1):
                    u2 = path[k]
                    prev = match_l[u2]
                    match_l[u2] = v
                    match_r[v] = u2
                    v = prev
                matching += 1
                break
            if dist[w] == dist[u] + 1:
                path.append(w)
        # 注: 付け替えでは、path[k] が元々マッチしていた右頂点を path[k-1] に渡す

# 二部グラフでは 最大独立集合 = 頂点数 - 最小頂点被覆 = 頂点数 - 最大マッチング（König の定理）
print(nl + nr - matching)
