N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
xs = [x for x, _ in P]
ys = [y for _, y in P]


def on_segment(px, py, a, b):
    (x1, y1), (x2, y2) = a, b
    if (x2 - x1) * (py - y1) != (y2 - y1) * (px - x1):
        return False
    return min(x1, x2) <= px <= max(x1, x2) and min(y1, y2) <= py <= max(y1, y2)


def inside(px, py):
    # 半直線 (px, py) -> (+∞, py + ε) との交差回数の偶奇
    c = False
    for i in range(N):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % N]
        if (y1 > py) != (y2 > py):
            # 交点の x 座標 > px かを整数で判定
            lhs = (px - x1) * (y2 - y1)
            rhs = (x2 - x1) * (py - y1)
            if (y2 - y1) > 0:
                if lhs < rhs:
                    c = not c
            else:
                if lhs > rhs:
                    c = not c
    return c


I = B = 0
for x in range(min(xs), max(xs) + 1):
    for y in range(min(ys), max(ys) + 1):
        if any(on_segment(x, y, P[i], P[(i + 1) % N]) for i in range(N)):
            B += 1
        elif inside(x, y):
            I += 1
print(I, B)
