N, Q = map(int, input().split())
a0 = list(map(int, input().split()))
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    G[u - 1].append(v - 1)
    G[v - 1].append(u - 1)

# 行きがけ順（オイラーツアー）、深さ、親、初期値での根からのパス和 f0
tin = [0] * N
depth = [0] * N
par = [0] * N
f0 = [0] * N
order = []
seen = [False] * N
seen[0] = True
f0[0] = a0[0]
st = [0]
while st:
    v = st.pop()
    tin[v] = len(order)
    order.append(v)
    for w in G[v]:
        if not seen[w]:
            seen[w] = True
            par[w] = v
            depth[w] = depth[v] + 1
            f0[w] = f0[v] + a0[w]
            st.append(w)
size = [1] * N
for v in reversed(order[1:]):
    size[par[v]] += size[v]

# O(1) LCA（行きがけ順の区間で深さ最小の頂点の親）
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
    return par[min(t[a], t[b - (1 << k) + 1]) % N]


# 区間加算・一点取得の BIT を 2 本（差分を BIT で持つ）
# 部分木 v に x を足すと、その中の頂点 w について
#   値は x 増え、根から w へのパス和 f(w) は x * (depth[w] - depth[v] + 1) 増える
# そこで A(w) = Σ x、B(w) = Σ x * (1 - depth[v]) を持てば
#   値の増分 = A(w)、パス和の増分 = depth[w] * A(w) + B(w)
bitA = [0] * (N + 1)
bitB = [0] * (N + 1)


def add(bit, i, x):
    i += 1
    while i <= N:
        bit[i] += x
        i += i & -i


def get(bit, i):
    i += 1
    s = 0
    while i:
        s += bit[i]
        i -= i & -i
    return s


def f(w):
    t = tin[w]
    return f0[w] + depth[w] * get(bitA, t) + get(bitB, t)


out = []
for _ in range(Q):
    c, x, y = map(int, input().split())
    if c == 1:
        v = x - 1
        l, r = tin[v], tin[v] + size[v]
        add(bitA, l, y)
        add(bitA, r, -y)
        cb = y * (1 - depth[v])
        add(bitB, l, cb)
        add(bitB, r, -cb)
    else:
        u, v = x - 1, y - 1
        w = lca(u, v)
        out.append(f(u) + f(v) - 2 * f(w) + a0[w] + get(bitA, tin[w]))
print('\n'.join(map(str, out)))
