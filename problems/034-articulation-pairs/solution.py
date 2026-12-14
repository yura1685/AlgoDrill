N, M = map(int, input().split())
adj = [[] for _ in range(N)]
for i in range(M):
    u, v = map(int, input().split())
    adj[u - 1].append((v - 1, i))
    adj[v - 1].append((u - 1, i))

# 非再帰 DFS で ord, low, 部分木サイズを求める
ord_ = [-1] * N
low = [0] * N
sz = [1] * N
parent = [-1] * N
pedge = [-1] * N
it = [0] * N
ord_[0] = low[0] = 0
order = 1
stack = [0]
# sep[v] = v を取り除いたとき独立した成分になる子の部分木サイズの和と、そのサイズの 2 乗系の和
sep_sum = [0] * N
sep_pairs = [0] * N
while stack:
    v = stack[-1]
    if it[v] < len(adj[v]):
        w, e = adj[v][it[v]]
        it[v] += 1
        if e == pedge[v]:
            continue
        if ord_[w] == -1:
            ord_[w] = low[w] = order
            order += 1
            parent[w] = v
            pedge[w] = e
            stack.append(w)
        elif ord_[w] < low[v]:
            low[v] = ord_[w]
    else:
        stack.pop()
        p = parent[v]
        if p >= 0:
            sz[p] += sz[v]
            if low[v] < low[p]:
                low[p] = low[v]
            if low[v] >= ord_[p]:
                s = sz[v]
                sep_sum[p] += s
                sep_pairs[p] += s * (s - 1) // 2

total = (N - 1) * (N - 2) // 2
out = []
for v in range(N):
    rest = N - 1 - sep_sum[v]
    out.append(total - sep_pairs[v] - rest * (rest - 1) // 2)
print('\n'.join(map(str, out)))
