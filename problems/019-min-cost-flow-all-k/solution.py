from heapq import heappush, heappop

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]

# 頂点: 始点 S, 行 0..H-1, 列 H..H+W-1, 終点 T
S = H + W
T = S + 1
n = T + 1
to = []
cap = []
cost = []
G = [[] for _ in range(n)]


def add_edge(u, v, c):
    """容量 1、コスト c の辺と、その逆辺を追加する"""
    G[u].append(len(to))
    to.append(v)
    cap.append(1)
    cost.append(c)
    G[v].append(len(to))
    to.append(u)
    cap.append(0)
    cost.append(-c)


for i in range(H):
    add_edge(S, i, 0)
for j in range(W):
    add_edge(H + j, T, 0)
for i in range(H):
    for j in range(W):
        add_edge(i, H + j, -A[i][j])  # 和の最大化 = コスト (-A) の最小化

# 負のコストがあるので、最初のポテンシャルを最短距離で初期化する。
# グラフは S -> 行 -> 列 -> T の DAG なので、順に緩和するだけで求まる
h = [0] * n
for j in range(W):
    h[H + j] = min(-A[i][j] for i in range(H))
h[T] = min(h[H + j] for j in range(W))

INF = float('inf')
ans = []
total = 0
for _ in range(min(H, W)):
    # 被約コスト cost + h[u] - h[v] >= 0 の下で Dijkstra
    dist = [INF] * n
    prev = [-1] * n
    dist[S] = 0
    pq = [(0, S)]
    while pq:
        d, u = heappop(pq)
        if d > dist[u]:
            continue
        hu = h[u]
        for e in G[u]:
            if cap[e]:
                v = to[e]
                nd = d + cost[e] + hu - h[v]
                if nd < dist[v]:
                    dist[v] = nd
                    prev[v] = e
                    heappush(pq, (nd, v))
    for v in range(n):
        if dist[v] < INF:
            h[v] += dist[v]
    # 最短路に沿って 1 流す。増やしたコストは h[T] - h[S]
    v = T
    while v != S:
        e = prev[v]
        cap[e] -= 1
        cap[e ^ 1] += 1
        v = to[e ^ 1]
    total += h[T] - h[S]
    ans.append(-total)
print('\n'.join(map(str, ans)))
