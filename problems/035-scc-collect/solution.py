N, M = map(int, input().split())
W = list(map(int, input().split()))
g = [[] for _ in range(N)]
rg = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)
    rg[v - 1].append(u - 1)

# 1 回目: 帰りがけ順を求める（非再帰）
visited = [False] * N
post = []
it = [0] * N
for s in range(N):
    if visited[s]:
        continue
    visited[s] = True
    stack = [s]
    while stack:
        v = stack[-1]
        if it[v] < len(g[v]):
            w = g[v][it[v]]
            it[v] += 1
            if not visited[w]:
                visited[w] = True
                stack.append(w)
        else:
            stack.pop()
            post.append(v)

# 2 回目: 逆グラフで帰りがけ順の遅い頂点から。成分番号はトポロジカル順になる
comp = [-1] * N
k = 0
for s in reversed(post):
    if comp[s] != -1:
        continue
    comp[s] = k
    stack = [s]
    while stack:
        v = stack.pop()
        for w in rg[v]:
            if comp[w] == -1:
                comp[w] = k
                stack.append(w)
    k += 1

S = [0] * k
for v in range(N):
    S[comp[v]] += W[v]
cg = [[] for _ in range(k)]
for v in range(N):
    for w in g[v]:
        if comp[v] != comp[w]:
            cg[comp[v]].append(comp[w])

NEG = -1
best = [NEG] * k
best[comp[0]] = S[comp[0]]
for c in range(k):  # トポロジカル順
    if best[c] == NEG:
        continue
    b = best[c]
    for d in cg[c]:
        if b + S[d] > best[d]:
            best[d] = b + S[d]
print('\n'.join(str(best[comp[t]]) for t in range(N)))
