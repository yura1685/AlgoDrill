from heapq import heappush, heappop
from bisect import bisect_left

N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
G = [[] for _ in range(N)]
for u, v, w in E:
    G[u - 1].append((v - 1, w))
    G[v - 1].append((u - 1, w))


def dijkstra(s):
    INF = float('inf')
    d = [INF] * N
    d[s] = 0
    pq = [(0, s)]
    while pq:
        dv, v = heappop(pq)
        if dv > d[v]:
            continue
        for w, c in G[v]:
            nd = dv + c
            if nd < d[w]:
                d[w] = nd
                heappush(pq, (nd, w))
    return d


d1 = dijkstra(0)
dn = dijkstra(N - 1)
D = d1[N - 1]

# 最短路に使われうる辺（向き u -> v で d1[u] + w + dn[v] == D）を、
# 距離の区間 [d1[u], d1[v]] として集める
iv = []
for i, (u, v, w) in enumerate(E):
    u -= 1
    v -= 1
    if d1[u] + w + dn[v] == D:
        iv.append((d1[u], d1[v], i))
    elif d1[v] + w + dn[u] == D:
        iv.append((d1[v], d1[u], i))

# 辺 e が必須 <=> 他のどの候補辺の区間とも、開区間として重ならない
# 左端でソートし、「左端が b 未満の辺」（接頭辞）の右端の最大値（e 自身を除く）が a より大きいか調べる
iv.sort()
starts = [a for a, b, i in iv]
# 接頭辞ごとの右端の最大値と、そのときの辺の位置、2 番目に大きい右端
top1 = []
top1_pos = []
top2 = []
m1 = m2 = -1
p1 = -1
for k, (a, b, i) in enumerate(iv):
    if b > m1:
        m2 = m1
        m1, p1 = b, k
    elif b > m2:
        m2 = b
    top1.append(m1)
    top1_pos.append(p1)
    top2.append(m2)

ans = []
for k, (a, b, i) in enumerate(iv):
    j = bisect_left(starts, b) - 1  # 左端が b 未満の辺は iv[0..j]（k 自身を含む）
    best = top2[j] if top1_pos[j] == k else top1[j]
    if best <= a:
        ans.append(i + 1)
ans.sort()
print(len(ans))
print(*ans)
