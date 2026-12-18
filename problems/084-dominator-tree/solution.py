N, M = map(int, input().split())
g = [[] for _ in range(N)]
rg = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)
    rg[v - 1].append(u - 1)

# 頂点 0 からの DFS で行きがけ順の番号を付ける
num = [-1] * N
order = []
par = [-1] * N
num[0] = 0
order.append(0)
stack = [(0, 0)]
while stack:
    v, i = stack.pop()
    if i < len(g[v]):
        stack.append((v, i + 1))
        w = g[v][i]
        if num[w] == -1:
            num[w] = len(order)
            order.append(w)
            par[w] = v
            stack.append((w, 0))

# Lengauer–Tarjan 法（経路圧縮のみの版）
semi = num[:]  # 準支配点（DFS 番号で持つ）
label = list(range(N))
anc = [-1] * N
idom = [-1] * N
bucket = [[] for _ in range(N)]


def evaluate(v):
    if anc[v] == -1:
        return v
    path = []
    x = v
    while anc[anc[x]] != -1:
        path.append(x)
        x = anc[x]
    for x in reversed(path):
        a = anc[x]
        if semi[label[a]] < semi[label[x]]:
            label[x] = label[a]
        anc[x] = anc[a]
    return label[v]


for w in reversed(order[1:]):
    for v in rg[w]:
        if num[v] == -1:
            continue
        u = evaluate(v)
        if semi[u] < semi[w]:
            semi[w] = semi[u]
    bucket[order[semi[w]]].append(w)
    p = par[w]
    anc[w] = p
    for v in bucket[p]:
        u = evaluate(v)
        idom[v] = u if semi[u] < semi[v] else p
    bucket[p] = []
for w in order[1:]:
    if idom[w] != order[semi[w]]:
        idom[w] = idom[idom[w]]

# 支配木の部分木の大きさ（idom は DFS 木の祖先なので、行きがけ順の逆に足し込める）
size = [0] * N
for w in reversed(order):
    size[w] += 1
    if w:
        size[idom[w]] += size[w]
print(*[max(size[u] - 1, 0) for u in range(1, N)])
