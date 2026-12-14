N = int(input())
P = sorted(set(tuple(map(int, input().split())) for _ in range(N)))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


# Andrew の monotone chain で凸包（反時計回り、一直線上の点は除く）
if len(P) <= 2:
    hull = P
else:
    lower = []
    for p in P:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(P):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]


def d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


h = len(hull)
if h == 1:
    print(0)
elif h == 2:
    print(d2(hull[0], hull[1]))
else:
    # 回転キャリパー: 辺 (i, i+1) に対して最も遠い頂点 j を、i と一緒に一周だけ進める
    best = 0
    j = 1
    for i in range(h):
        a, b = hull[i], hull[(i + 1) % h]
        # 辺 ab からの距離（= 外積の大きさ）が増える間 j を進める
        while cross(a, b, hull[(j + 1) % h]) > cross(a, b, hull[j]):
            j = (j + 1) % h
        best = max(best, d2(a, hull[j]), d2(b, hull[j]))
    print(best)
