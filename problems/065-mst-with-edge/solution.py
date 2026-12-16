from collections import deque

N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]

# クラスカル法で最小全域木
par = list(range(N + 1))


def find(x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


tree = [[] for _ in range(N + 1)]
mst = 0
for i in sorted(range(M), key=lambda i: E[i][2]):
    u, v, w = E[i]
    ru, rv = find(u), find(v)
    if ru != rv:
        par[ru] = rv
        mst += w
        tree[u].append((v, w))
        tree[v].append((u, w))

# 根からの BFS で親・深さ・親への辺の重み
LOG = max(1, N.bit_length())
up = [[0] * (N + 1) for _ in range(LOG)]
mx = [[0] * (N + 1) for _ in range(LOG)]
depth = [0] * (N + 1)
seen = [False] * (N + 1)
seen[1] = True
up[0][1] = 1
q = deque([1])
while q:
    v = q.popleft()
    for w, c in tree[v]:
        if not seen[w]:
            seen[w] = True
            depth[w] = depth[v] + 1
            up[0][w] = v
            mx[0][w] = c
            q.append(w)

# ダブリング: 2^k 個上の祖先と、そこまでの辺の重みの最大値
for k in range(1, LOG):
    upk, upp = up[k], up[k - 1]
    mxk, mxp = mx[k], mx[k - 1]
    for v in range(1, N + 1):
        m = upp[v]
        upk[v] = upp[m]
        a, b = mxp[v], mxp[m]
        mxk[v] = a if a > b else b


def path_max(u, v):
    res = 0
    if depth[u] < depth[v]:
        u, v = v, u
    d = depth[u] - depth[v]
    k = 0
    while d:
        if d & 1:
            if mx[k][u] > res:
                res = mx[k][u]
            u = up[k][u]
        d >>= 1
        k += 1
    if u == v:
        return res
    for k in range(LOG - 1, -1, -1):
        if up[k][u] != up[k][v]:
            if mx[k][u] > res:
                res = mx[k][u]
            if mx[k][v] > res:
                res = mx[k][v]
            u = up[k][u]
            v = up[k][v]
    return max(res, mx[0][u], mx[0][v])


print('\n'.join(str(mst + w - path_max(u, v)) for u, v, w in E))
