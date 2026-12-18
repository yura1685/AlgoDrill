from collections import deque

H, W = map(int, input().split())
C = [input() for _ in range(H)]
pts = []
for i in range(H):
    for j in range(W):
        if C[i][j] == 'o':
            pts.append(i * W + j)
        elif C[i][j] == 'S':
            s = i * W + j
        elif C[i][j] == 'G':
            g = i * W + j
K = len(pts)
INF = float('inf')
wall = [C[p // W][p % W] == '#' for p in range(H * W)]


def bfs(src):
    d = [-1] * (H * W)
    d[src] = 0
    q = deque([src])
    while q:
        p = q.popleft()
        i, j = divmod(p, W)
        for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= ni < H and 0 <= nj < W:
                np_ = ni * W + nj
                if not wall[np_] and d[np_] == -1:
                    d[np_] = d[p] + 1
                    q.append(np_)
    return d


def to_dist(d, targets):
    return [d[t] if d[t] >= 0 else INF for t in targets]


ds = bfs(s)
if K == 0:
    print(ds[g] if ds[g] >= 0 else -1)
else:
    start = to_dist(ds, pts)  # S -> 各スタンプ台
    dist = []  # スタンプ台どうし
    goal = []  # スタンプ台 -> G
    for p in pts:
        d = bfs(p)
        dist.append(to_dist(d, pts))
        goal.append(d[g] if d[g] >= 0 else INF)

    full = 1 << K
    dp = [[INF] * K for _ in range(full)]
    for v in range(K):
        dp[1 << v][v] = start[v]
    for S in range(1, full):
        row = dp[S]
        for v in range(K):
            c = row[v]
            if c == INF or not S >> v & 1:
                continue
            dv = dist[v]
            for w in range(K):
                if S >> w & 1:
                    continue
                nc = c + dv[w]
                T = dp[S | 1 << w]
                if nc < T[w]:
                    T[w] = nc
    ans = min(dp[full - 1][v] + goal[v] for v in range(K))
    print(ans if ans < INF else -1)
