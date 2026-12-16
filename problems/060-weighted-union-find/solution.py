N, Q = map(int, input().split())
parent = list(range(N + 1))
size = [1] * (N + 1)
diff = [0] * (N + 1)  # h_v - h_parent(v)


def find(v):
    # 根を返し、経路上の頂点の親を根に、diff を根との差に付け替える
    path = []
    while parent[v] != v:
        path.append(v)
        v = parent[v]
    root = v
    acc = 0
    for u in reversed(path):  # 根に近い方から
        acc += diff[u]
        diff[u] = acc
        parent[u] = root
    return root


out = []
for _ in range(Q):
    q = list(map(int, input().split()))
    a, b = q[1], q[2]
    ra, rb = find(a), find(b)
    if q[0] == 1:
        d = q[3]
        if ra == rb:
            out.append('Yes' if diff[b] - diff[a] == d else 'No')
        else:
            w = d + diff[a] - diff[b]  # h_rb - h_ra
            if size[ra] < size[rb]:
                ra, rb, w = rb, ra, -w
            parent[rb] = ra
            diff[rb] = w
            size[ra] += size[rb]
            out.append('Yes')
    else:
        out.append(str(diff[b] - diff[a]) if ra == rb else '?')
print('\n'.join(out))
