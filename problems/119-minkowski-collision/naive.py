N, M = map(int, input().split())
P = [tuple(map(int, input().split())) for _ in range(N)]
R = [tuple(map(int, input().split())) for _ in range(M)]
# 頂点どうしの差をすべて作り、その凸包の面積を求める
pts = sorted({(a - c, b - d) for a, b in P for c, d in R})


def half(points):
    h = []
    for x, y in points:
        while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (y - h[-2][1]) - (h[-1][1] - h[-2][1]) * (x - h[-2][0]) <= 0:
            h.pop()
        h.append((x, y))
    return h[:-1]


hull = half(pts) + half(pts[::-1])
print(sum(hull[i - 1][0] * hull[i][1] - hull[i - 1][1] * hull[i][0] for i in range(len(hull))))
