N, M, Q = map(int, input().split())
to, cap0 = [], []            # e と e^1 が 1 組。向きのない辺なので、両方向とも容量 c
graph = [[] for _ in range(N)]
for _ in range(M):
    u, v, c = map(int, input().split())
    graph[u - 1].append(len(to))
    to.append(v - 1)
    cap0.append(c)
    graph[v - 1].append(len(to))
    to.append(u - 1)
    cap0.append(c)


def max_flow(s, t):
    """Dinic 法。最大流の値と、最小カットの s 側かどうかの表を返す"""
    cap = cap0[:]
    flow = 0
    while True:
        # 残余グラフでの s からの距離
        level = [-1] * N
        level[s] = 0
        queue = [s]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[t] < 0:
            return flow, [x >= 0 for x in level]
        # 距離が 1 ずつ増える道だけを使って流せるだけ流す
        it = [0] * N
        path = []  # s から今の頂点までに使った辺
        v = s
        while True:
            if v == t:
                f = min(cap[e] for e in path)
                flow += f
                for e in path:
                    cap[e] -= f
                    cap[e ^ 1] += f
                k = 0  # 容量がなくなった最初の辺の手前まで戻る
                while cap[path[k]]:
                    k += 1
                v = to[path[k] ^ 1]
                path = path[:k]
            elif it[v] < len(graph[v]):
                e = graph[v][it[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    path.append(e)
                    v = to[e]
                else:
                    it[v] += 1
            elif path:
                v = to[path.pop() ^ 1]
                it[v] += 1
            else:
                break


# Gusfield の方法で Gomory–Hu 木を作り、すべての組の答えを表にする
par = [0] * N
f = [[0] * N for _ in range(N)]
for s in range(1, N):
    t = par[s]
    w, side = max_flow(s, t)
    for i in range(s + 1, N):
        if par[i] == t and side[i]:
            par[i] = s
    for u in range(s):
        f[s][u] = f[u][s] = w if u == t else min(w, f[t][u])

ans = []
for _ in range(Q):
    s, t = map(int, input().split())
    ans.append(f[s - 1][t - 1])
print(*ans, sep='\n')
