N, Q = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)

# 非再帰 DFS でオイラーツアー（頂点を訪れるたびに記録）と親・深さ・行きがけ順
parent = [-1] * N
depth = [0] * N
first = [0] * N
order = []
euler = []
it = [0] * N
stack = [0]
seen = [False] * N
seen[0] = True
order.append(0)
euler.append(0)
while stack:
    v = stack[-1]
    if it[v] < len(adj[v]):
        w = adj[v][it[v]]
        it[v] += 1
        if not seen[w]:
            seen[w] = True
            parent[w] = v
            depth[w] = depth[v] + 1
            first[w] = len(euler)
            euler.append(w)
            order.append(w)
            stack.append(w)
    else:
        stack.pop()
        if stack:
            euler.append(stack[-1])

# スパーステーブル（深さ * N + 頂点 の最小値）で LCA を O(1) に
key = [depth[v] * N + v for v in euler]
table = [key]
k = 1
while 2 * k <= len(key):
    prev = table[-1]
    table.append([a if a < b else b for a, b in zip(prev, prev[k:])])
    k *= 2


def lca(u, v):
    l, r = first[u], first[v]
    if l > r:
        l, r = r, l
    j = (r - l + 1).bit_length() - 1
    t = table[j]
    a, b = t[l], t[r - (1 << j) + 1]
    return (a if a < b else b) % N


# 木の上のいもす法: u, v に +1、lca に -1、lca の親に -1
add = [0] * N
for _ in range(Q):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    w = lca(u, v)
    add[u] += 1
    add[v] += 1
    add[w] -= 1
    if parent[w] >= 0:
        add[parent[w]] -= 1

# 部分木の和（行きがけ順の逆順に親へ足す）
for v in reversed(order):
    if parent[v] >= 0:
        add[parent[v]] += add[v]
print(*add)
