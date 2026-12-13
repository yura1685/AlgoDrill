from bisect import bisect_left

N, Q = map(int, input().split())
I = [tuple(map(int, input().split())) for _ in range(N)]

# 座標圧縮（左端だけで十分: 「今の位置以上から始まる区間」を探すので）
xs = sorted(set(l for l, r in I))
K = len(xs)
# best[j] = 左端が xs[j] 以上の区間のうち、右端の最小値
INF = float('inf')
best = [INF] * (K + 1)
for l, r in I:
    j = bisect_left(xs, l)
    if r < best[j]:
        best[j] = r
for j in range(K - 1, -1, -1):
    if best[j + 1] < best[j]:
        best[j] = best[j + 1]

# nxt[j] = 位置 xs[j] から貪欲に 1 つ区間を取ったあとの状態（次に見る左端の添字）
# 右端 r で終わったら、次は左端が r 以上の区間を探す（区間は [l, r) なので端点の共有は可）
# 状態 K は「もう取れない」を表す番兵。到達位置（右端）も持っておく
nxt = [K] * (K + 1)
reach = [INF] * (K + 1)
for j in range(K):
    if best[j] < INF:
        nxt[j] = bisect_left(xs, best[j])
        reach[j] = best[j]

# ダブリング: up[k][j] = 2^k 回進んだ後の状態, far[k][j] = そのときの右端
up = [nxt]
far = [reach]
for _ in range(17):
    u, f = up[-1], far[-1]
    up.append([u[u[j]] for j in range(K + 1)])
    far.append([f[u[j]] for j in range(K + 1)])
LOG = len(up)

out = []
for _ in range(Q):
    L, R = map(int, input().split())
    j = bisect_left(xs, L)
    ans = 0
    for k in range(LOG - 1, -1, -1):
        if far[k][j] <= R:
            ans += 1 << k
            j = up[k][j]
    out.append(ans)
print('\n'.join(map(str, out)))
