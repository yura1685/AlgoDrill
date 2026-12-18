def read_tree(n):
    adj = [[] for _ in range(n)]
    for _ in range(n - 1):
        a, b = map(int, input().split())
        adj[a - 1].append(b - 1)
        adj[b - 1].append(a - 1)
    return adj


def centers(adj):
    # 葉を外側から一枚ずつはがし、最後に残った 1 個か 2 個が中心
    n = len(adj)
    deg = [len(x) for x in adj]
    layer = [v for v in range(n) if deg[v] <= 1]
    left = n
    while left > 2:
        left -= len(layer)
        nxt = []
        for v in layer:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1:
                    nxt.append(w)
        layer = nxt
    return layer


def canon(adj, root, table):
    # 根付き木の形に番号を付ける（同じ形なら同じ番号）
    n = len(adj)
    parent = [-1] * n
    parent[root] = root
    order = [root]
    for v in order:
        for w in adj[v]:
            if parent[w] == -1:
                parent[w] = v
                order.append(w)
    children = [[] for _ in range(n)]
    for v in reversed(order):
        key = tuple(sorted(children[v]))
        if key not in table:
            table[key] = len(table)
        if v != root:
            children[parent[v]].append(table[key])
    return table[tuple(sorted(children[root]))]


T = int(input())
for _ in range(T):
    N = int(input())
    A = read_tree(N)
    B = read_tree(N)
    ca, cb = centers(A), centers(B)
    if len(ca) != len(cb):
        print('No')
        continue
    table = {}
    x = canon(A, ca[0], table)
    print('Yes' if any(canon(B, c, table) == x for c in cb) else 'No')
