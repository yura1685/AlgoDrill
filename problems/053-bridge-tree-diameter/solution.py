from collections import deque

N, M = map(int, input().split())
adj = [[] for _ in range(N)]
for i in range(M):
    u, v = map(int, input().split())
    adj[u - 1].append((v - 1, i))
    adj[v - 1].append((u - 1, i))

# lowlink で橋を求める（親へ戻る辺は辺番号で除外）
ord_ = [-1] * N
low = [0] * N
pedge = [-1] * N
parent = [-1] * N
it = [0] * N
is_bridge = [False] * M
ord_[0] = 0
cnt = 1
stack = [0]
while stack:
    v = stack[-1]
    if it[v] < len(adj[v]):
        w, e = adj[v][it[v]]
        it[v] += 1
        if e == pedge[v]:
            continue
        if ord_[w] == -1:
            ord_[w] = low[w] = cnt
            cnt += 1
            parent[w] = v
            pedge[w] = e
            stack.append(w)
        elif ord_[w] < low[v]:
            low[v] = ord_[w]
    else:
        stack.pop()
        p = parent[v]
        if p >= 0:
            if low[v] < low[p]:
                low[p] = low[v]
            if low[v] > ord_[p]:
                is_bridge[pedge[v]] = True

# 橋を使わずに行き来できる成分に分ける
comp = [-1] * N
K = 0
for s in range(N):
    if comp[s] != -1:
        continue
    comp[s] = K
    st = [s]
    while st:
        v = st.pop()
        for w, e in adj[v]:
            if not is_bridge[e] and comp[w] == -1:
                comp[w] = K
                st.append(w)
    K += 1

# 橋木の直径（BFS 2 回）
tree = [[] for _ in range(K)]
B = 0
for v in range(N):
    for w, e in adj[v]:
        if is_bridge[e] and v < w:
            tree[comp[v]].append(comp[w])
            tree[comp[w]].append(comp[v])
            B += 1


def bfs(s):
    dist = [-1] * K
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for w in tree[v]:
            if dist[w] == -1:
                dist[w] = dist[v] + 1
                q.append(w)
    far = max(range(K), key=dist.__getitem__)
    return far, dist[far]


x, _ = bfs(0)
_, diam = bfs(x)
print(B - diam)
