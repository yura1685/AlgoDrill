MOD = 998244353

N = int(input())
W = list(map(int, input().split()))
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v, c = map(int, input().split())
    u -= 1
    v -= 1
    G[u].append((v, c))
    G[v].append((u, c))

# 頂点 0 を根として DFS 順と親を求める
parent = [-1] * N
pc = [0] * N  # 親へ向かう辺の長さ
order = []
seen = [False] * N
seen[0] = True
stack = [0]
while stack:
    v = stack.pop()
    order.append(v)
    for u, c in G[v]:
        if not seen[u]:
            seen[u] = True
            parent[u] = v
            pc[u] = c
            stack.append(u)

# 部分木内の (Σw, Σw·d, Σw·d²)、d は部分木の根からの距離
s0 = W[:]
s1 = [0] * N
s2 = [0] * N
for v in reversed(order):
    p = parent[v]
    if p < 0:
        continue
    c = pc[v]
    s0[p] = (s0[p] + s0[v]) % MOD
    s1[p] = (s1[p] + s1[v] + c * s0[v]) % MOD
    s2[p] = (s2[p] + s2[v] + 2 * c * s1[v] + c * c % MOD * s0[v]) % MOD

# 全方位：t* は木全体を v から見たときの値
t0 = [0] * N
t1 = [0] * N
t2 = [0] * N
t0[0], t1[0], t2[0] = s0[0], s1[0], s2[0]
for v in order:
    p = parent[v]
    if p < 0:
        continue
    c = pc[v]
    cc = c * c % MOD
    # 親 p から見た全体から、v の部分木の寄与を除く → p 側の成分
    a0 = (t0[p] - s0[v]) % MOD
    a1 = (t1[p] - s1[v] - c * s0[v]) % MOD
    a2 = (t2[p] - s2[v] - 2 * c * s1[v] - cc * s0[v]) % MOD
    # p 側の成分を辺 c ぶん平行移動して v の部分木と合わせる
    t0[v] = (s0[v] + a0) % MOD
    t1[v] = (s1[v] + a1 + c * a0) % MOD
    t2[v] = (s2[v] + a2 + 2 * c * a1 + cc * a0) % MOD

print('\n'.join(map(str, t2)))
