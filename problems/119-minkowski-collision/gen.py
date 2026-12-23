import random
import sys

random.seed(int(sys.argv[1]))
X = random.choice([2, 5, 20])


def half(points):
    h = []
    for x, y in points:
        while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (y - h[-2][1]) - (h[-1][1] - h[-2][1]) * (x - h[-2][0]) <= 0:
            h.pop()
        h.append((x, y))
    return h[:-1]


def polygon():
    while True:
        k = random.randint(3, 12)
        pts = sorted({(random.randint(-X, X), random.randint(-X, X)) for _ in range(k)})
        if len(pts) < 3:
            continue
        hull = half(pts) + half(pts[::-1])
        if len(hull) >= 3:
            s = random.randrange(len(hull))
            return hull[s:] + hull[:s]


P, R = polygon(), polygon()
print(len(P), len(R))
for x, y in P + R:
    print(x, y)
