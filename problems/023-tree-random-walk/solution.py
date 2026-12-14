N, Q = map(int, input().split())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    G[a - 1].append(b - 1)
    G[b - 1].append(a - 1)

# 頂点 0 を根とする DFS 順と親
par = [-1] * N
depth = [0] * N
order = []
st = [0]
seen = [False] * N
seen[0] = True
while st:
    v = st.pop()
    order.append(v)
    for w in G[v]:
        if not seen[w]:
            seen[w] = True
            par[w] = v
            depth[w] = depth[v] + 1
            st.append(w)
sz = [1] * N
for v in reversed(order[1:]):
    sz[par[v]] += sz[v]

# 子 c から親へ上がる期待歩数は 2 sz(c) - 1、親から子 c へ下りる期待歩数は 2 (N - sz(c)) - 1
# up[v] = v から根まで上がる期待歩数, down[v] = 根から v まで下りる期待歩数
up = [0] * N
down = [0] * N
for v in order[1:]:
    up[v] = up[par[v]] + 2 * sz[v] - 1
    down[v] = down[par[v]] + 2 * (N - sz[v]) - 1

# ダブリングで LCA
LOG = max(1, N.bit_length())
anc = [[p if p >= 0 else 0 for p in par]]
for _ in range(LOG - 1):
    a = anc[-1]
    anc.append([a[a[v]] for v in range(N)])


def lca(a, b):
    if depth[a] < depth[b]:
        a, b = b, a
    d = depth[a] - depth[b]
    k = 0
    while d:
        if d & 1:
            a = anc[k][a]
        d >>= 1
        k += 1
    if a == b:
        return a
    for k in range(LOG - 1, -1, -1):
        if anc[k][a] != anc[k][b]:
            a = anc[k][a]
            b = anc[k][b]
    return anc[0][a]


out = []
for _ in range(Q):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    l = lca(u, v)
    out.append(up[u] - up[l] + down[v] - down[l])
print('\n'.join(map(str, out)))
