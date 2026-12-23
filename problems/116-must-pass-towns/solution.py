N, M, Q = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)

# DFS で ord と low を求める
order = [-1] * N
low = [0] * N
par = [-1] * N
it = [0] * N  # 隣の頂点をどこまで見たか
seq = [0]     # 訪れた順の頂点
order[0] = 0
v = 0
while v != -1:
    if it[v] < len(adj[v]):
        u = adj[v][it[v]]
        it[v] += 1
        if order[u] == -1:
            par[u] = v
            order[u] = low[u] = len(seq)
            seq.append(u)
            v = u
        elif u != par[v] and order[u] < low[v]:
            low[v] = order[u]
    else:
        p = par[v]
        if p != -1 and low[v] < low[p]:
            low[p] = low[v]
        v = p

# Block-Cut Tree：0, ..., N-1 は元の頂点、N, N+1, ... はブロック
parent = [-1] * N
dep = [0] * N
nodes = [0]  # 親が先に来る順番
for v in seq[1:]:
    p = par[v]
    if low[v] >= order[p]:  # (p, v) から新しいブロックが始まる
        b = len(parent)
        parent.append(p)
        dep.append(dep[p] + 1)
        nodes.append(b)
    else:                   # p とその親を結ぶ辺と同じブロック
        b = parent[p]
    parent[v] = b
    dep[v] = dep[b] + 1
    nodes.append(v)

# LCA のための HL 分解
V = len(parent)
size = [1] * V
heavy = [-1] * V
for v in reversed(nodes[1:]):
    p = parent[v]
    size[p] += size[v]
    if heavy[p] == -1 or size[v] > size[heavy[p]]:
        heavy[p] = v
head = [0] * V
for v in nodes[1:]:
    p = parent[v]
    head[v] = head[p] if heavy[p] == v else v

ans = []
for _ in range(Q):
    a, b = map(int, input().split())
    a -= 1
    b -= 1
    dist = dep[a] + dep[b]
    while head[a] != head[b]:
        if dep[head[a]] >= dep[head[b]]:
            a = parent[head[a]]
        else:
            b = parent[head[b]]
    dist -= 2 * min(dep[a], dep[b])
    ans.append(dist // 2 - 1)
print(*ans, sep='\n')
