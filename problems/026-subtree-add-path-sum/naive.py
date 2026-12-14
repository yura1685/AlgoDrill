N, Q = map(int, input().split())
a = list(map(int, input().split()))
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    G[u - 1].append(v - 1)
    G[v - 1].append(u - 1)
par = [-1] * N
order = [0]
for v in order:
    for w in G[v]:
        if w != par[v]:
            par[w] = v
            order.append(w)
for _ in range(Q):
    c, x, y = map(int, input().split())
    if c == 1:
        st = [x - 1]
        while st:
            v = st.pop()
            a[v] += y
            st += [w for w in G[v] if w != par[v]]
    else:
        # u から根までの頂点集合と v から根までの頂点集合の対称差 + LCA
        def path(v):
            p = []
            while v != -1:
                p.append(v)
                v = par[v]
            return p
        pu, pv = path(x - 1), path(y - 1)
        su, sv = set(pu), set(pv)
        l = next(v for v in pu if v in sv)
        print(sum(a[v] for v in su ^ sv) + a[l])
