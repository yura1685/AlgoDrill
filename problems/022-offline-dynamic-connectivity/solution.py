N, Q = map(int, input().split())
qs = [tuple(map(int, input().split())) for _ in range(Q)]

# 各辺が存在する時刻の区間 [l, r) を求める
alive = {}
intervals = []
for t, (c, u, v) in enumerate(qs):
    if u > v:
        u, v = v, u
    if c == 1:
        alive[(u, v)] = t
    elif c == 2:
        intervals.append((alive.pop((u, v)), t, u - 1, v - 1))
for (u, v), l in alive.items():
    intervals.append((l, Q, u - 1, v - 1))

# 時刻を葉とするセグメント木の各ノードに、そのノードの区間全体で存在する辺を載せる
size = 1
while size < Q:
    size *= 2
node_edges = [[] for _ in range(2 * size)]
for l, r, u, v in intervals:
    l += size
    r += size
    while l < r:
        if l & 1:
            node_edges[l].append((u, v))
            l += 1
        if r & 1:
            r -= 1
            node_edges[r].append((u, v))
        l >>= 1
        r >>= 1

# ロールバック可能な Union-Find（経路圧縮なし、サイズによる併合）
par = list(range(N))
sz = [1] * N
history = []  # 併合で子にした根（-1 は「何もしなかった」）


def find(x):
    while par[x] != x:
        x = par[x]
    return x


def unite(a, b):
    a = find(a)
    b = find(b)
    if a == b:
        history.append(-1)
        return
    if sz[a] < sz[b]:
        a, b = b, a
    par[b] = a
    sz[a] += sz[b]
    history.append(b)


def undo():
    b = history.pop()
    if b != -1:
        a = par[b]
        sz[a] -= sz[b]
        par[b] = b


# セグメント木を根から DFS する。ノードに入るときに辺を併合し、出るときに取り消す
out = []
stack = [1]
while stack:
    k = stack.pop()
    if k < 0:
        for _ in node_edges[~k]:
            undo()
        continue
    for u, v in node_edges[k]:
        unite(u, v)
    stack.append(~k)
    if k >= size:
        t = k - size
        if t < Q and qs[t][0] == 3:
            out.append('Yes' if find(qs[t][1] - 1) == find(qs[t][2] - 1) else 'No')
    else:
        stack.append(2 * k + 1)
        stack.append(2 * k)
print('\n'.join(out))
