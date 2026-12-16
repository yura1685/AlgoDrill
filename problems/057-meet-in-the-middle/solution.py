from bisect import bisect_right
from itertools import repeat

N, W = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]


def enumerate_half(its):
    # 部分集合すべての (重さ, 価値)
    ws, vs = [0], [0]
    for v, w in its:
        ws += [x + w for x in ws]
        vs += [x + v for x in vs]
    return ws, vs


wa, va = enumerate_half(items[:N // 2])
wb, vb = enumerate_half(items[N // 2:])

# 前半: 重さでソートし、価値の累積最大値をとる
order = sorted(range(len(wa)), key=wa.__getitem__)
WA = [wa[i] for i in order]
PM = []
m = -1
for i in order:
    if va[i] > m:
        m = va[i]
    PM.append(m)

# 後半の各部分集合について、残りの重さに入る前半の最良の価値
best = 0
pos = map(bisect_right, repeat(WA), [W - w for w in wb])
for p, v in zip(pos, vb):
    if p > 0:
        c = PM[p - 1] + v
        if c > best:
            best = c
print(best)
