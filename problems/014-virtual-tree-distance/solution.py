N = int(input())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    G[u - 1].append((v - 1, w))
    G[v - 1].append((u - 1, w))

# 頂点 0 を根とする DFS（非再帰）で、行きがけ順・深さ・重み付き深さ・親を求める
# （スタックから取り出した順に番号を振るので、これは正しい行きがけ順になる）
tin = [0] * N
depth = [0] * N
dist = [0] * N
par = [0] * N
order = []
seen = [False] * N
seen[0] = True
st = [0]
while st:
    v = st.pop()
    tin[v] = len(order)
    order.append(v)
    for w, c in G[v]:
        if not seen[w]:
            seen[w] = True
            par[w] = v
            depth[w] = depth[v] + 1
            dist[w] = dist[v] + c
            st.append(w)

# 部分木の範囲 [tin[v], tout[v]) を求める（u が v の祖先 <=> tin[u] <= tin[v] < tout[u]）
size = [1] * N
for v in reversed(order[1:]):
    size[par[v]] += size[v]
tout = [tin[v] + size[v] for v in range(N)]

# 行きがけ順での O(1) LCA:
# tin[u] < tin[v] のとき、行きがけ順の区間 (tin[u], tin[v]] で深さ最小の頂点 x の親が LCA
# 「深さ * N + 頂点番号」の最小値を Sparse Table で求める
sp = [[depth[v] * N + v for v in order]]
k = 1
while 2 * k <= N:
    t = sp[-1]
    sp.append(list(map(min, t, t[k:])))
    k *= 2


def lca(u, v):
    if u == v:
        return u
    a, b = tin[u], tin[v]
    if a > b:
        a, b = b, a
    a += 1
    k = (b - a + 1).bit_length() - 1
    t = sp[k]
    m = min(t[a], t[b - (1 << k) + 1])
    return par[m % N]


Q = int(input())
out = []
for _ in range(Q):
    k, *vs = map(int, input().split())
    vs = sorted(set(v - 1 for v in vs), key=tin.__getitem__)
    marked = set(vs)
    # 仮想木の頂点集合: 指定頂点と、行きがけ順で隣り合う 2 頂点の LCA
    nodes = set(vs)
    for i in range(len(vs) - 1):
        nodes.add(lca(vs[i], vs[i + 1]))
    nodes = sorted(nodes, key=tin.__getitem__)
    # スタックで親を決める（行きがけ順に並べると、親は「スタック上で自分の祖先である最深の頂点」）
    vpar = {}
    stack = []
    for v in nodes:
        while stack and not (tin[stack[-1]] <= tin[v] < tout[stack[-1]]):
            stack.pop()
        vpar[v] = stack[-1] if stack else -1
        stack.append(v)
    # 葉側から指定頂点の個数を集め、各辺の寄与 長さ × (下側の個数) × (上側の個数) を足す
    cnt = {v: (1 if v in marked else 0) for v in nodes}
    total = len(vs)
    ans = 0
    for v in reversed(nodes):
        p = vpar[v]
        if p != -1:
            ans += (dist[v] - dist[p]) * cnt[v] * (total - cnt[v])
            cnt[p] += cnt[v]
    out.append(ans)
print('\n'.join(map(str, out)))
