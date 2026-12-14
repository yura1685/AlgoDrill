N, Q = map(int, input().split())
H = list(map(int, input().split()))
adj = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)

# 親と、根から近い順の頂点列
parent = [-1] * N
order = [0]
seen = [False] * N
seen[0] = True
for v in order:
    for w in adj[v]:
        if not seen[w]:
            seen[w] = True
            parent[w] = v
            order.append(w)

# 部分木サイズと重い子
sz = [1] * N
heavy = [-1] * N
for v in reversed(order):
    p = parent[v]
    if p >= 0:
        sz[p] += sz[v]
for v in order[1:]:
    p = parent[v]
    if heavy[p] == -1 or sz[v] > sz[heavy[p]]:
        heavy[p] = v

# 重い子を先にたどる DFS 順で番号付け（heavy path を連続区間に）
head = [0] * N
pos = [0] * N
cur = 0
stack = [0]
while stack:
    h = stack.pop()  # heavy path の先頭
    v = h
    while v != -1:
        head[v] = h
        pos[v] = cur
        cur += 1
        for w in adj[v]:
            if w != parent[v] and w != heavy[v]:
                stack.append(w)
        v = heavy[v]

size = 1
while size < N:
    size *= 2
seg = [0] * (2 * size)
for v in range(N):
    seg[size + pos[v]] = H[v]
for k in range(size - 1, 0, -1):
    a, b = seg[2 * k], seg[2 * k + 1]
    seg[k] = a if a > b else b


def query(l, r):  # [l, r] の最大値
    l += size
    r += size + 1
    res = 0
    while l < r:
        if l & 1:
            if seg[l] > res:
                res = seg[l]
            l += 1
        if r & 1:
            r -= 1
            if seg[r] > res:
                res = seg[r]
        l >>= 1
        r >>= 1
    return res


out = []
for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        k = pos[a - 1] + size
        seg[k] = b
        k >>= 1
        while k:
            x, y = seg[2 * k], seg[2 * k + 1]
            seg[k] = x if x > y else y
            k >>= 1
    else:
        u, v = a - 1, b - 1
        res = 0
        while head[u] != head[v]:
            if pos[head[u]] < pos[head[v]]:
                u, v = v, u
            x = query(pos[head[u]], pos[u])
            if x > res:
                res = x
            u = parent[head[u]]
        if pos[u] > pos[v]:
            u, v = v, u
        x = query(pos[u], pos[v])
        if x > res:
            res = x
        out.append(res)
print('\n'.join(map(str, out)))
