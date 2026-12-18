MOD = 998244353
N, M = map(int, input().split())
parent = list(range(N))
size = [1] * N


def find(x):
    root = x
    while parent[root] != root:
        root = parent[root]
    while parent[x] != root:
        parent[x], x = root, parent[x]
    return root


for _ in range(M):
    u, v = map(int, input().split())
    a, b = find(u - 1), find(v - 1)
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]

sizes = [size[v] for v in range(N) if find(v) == v]
k = len(sizes)
if k == 1:
    print(1)
else:
    # 答え = N^(k-2) × (各連結成分の頂点数の積)
    ans = pow(N, k - 2, MOD)
    for s in sizes:
        ans = ans * s % MOD
    print(ans)
