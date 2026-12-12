from collections import deque

N, M, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

# Dinic 法による最大流
S, T = N, N + 1
V = N + 2
to = []
cap = []
G = [[] for _ in range(V)]


def add_edge(u, v, c, rc=0):
    G[u].append(len(to))
    to.append(v)
    cap.append(c)
    G[v].append(len(to))
    to.append(u)
    cap.append(rc)


INF = 1 << 62
base = 0
for i in range(N):
    m = max(A[i], B[i])
    base += m
    # S 側 = 方式 A、T 側 = 方式 B
    add_edge(S, i, m - B[i])  # i を B にすると切られる
    add_edge(i, T, m - A[i])  # i を A にすると切られる
for _ in range(M):
    x, y, c = map(int, input().split())
    add_edge(x - 1, y - 1, c, c)  # x, y が別の方式なら切られる
for _ in range(K):
    x, y = map(int, input().split())
    add_edge(x - 1, y - 1, INF)  # x が A (S 側) で y が B (T 側) は禁止


def bfs():
    level = [-1] * V
    level[S] = 0
    q = deque([S])
    while q:
        v = q.popleft()
        for e in G[v]:
            if cap[e] and level[to[e]] < 0:
                level[to[e]] = level[v] + 1
                q.append(to[e])
    return level


def dfs(level, it):
    """反復版 DFS で増加路を 1 本流す"""
    path = []
    v = S
    while True:
        if v == T:
            f = min(cap[e] for e in path)
            for e in path:
                cap[e] -= f
                cap[e ^ 1] += f
            return f
        adj = G[v]
        while it[v] < len(adj):
            e = adj[it[v]]
            u = to[e]
            if cap[e] and level[u] == level[v] + 1:
                break
            it[v] += 1
        else:
            if not path:
                return 0
            level[v] = -1  # 行き止まり
            e = path.pop()
            v = to[e ^ 1]
            it[v] += 1
            continue
        path.append(e)
        v = to[e]


flow = 0
while True:
    level = bfs()
    if level[T] < 0:
        break
    it = [0] * V
    while True:
        f = dfs(level, it)
        if not f:
            break
        flow += f
print(base - flow)
