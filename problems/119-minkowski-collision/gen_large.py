import random
import sys
from functools import cmp_to_key
from math import gcd

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'same shape', 'many vs triangle', 'triangle vs many', 'huge rectangles']
kind = CASES[seed % len(CASES)]
X = 10**8


def cmp(p, q):
    a = 0 if p[1] > 0 or (p[1] == 0 and p[0] > 0) else 1
    b = 0 if q[1] > 0 or (q[1] == 0 and q[0] > 0) else 1
    if a != b:
        return a - b
    s = p[0] * q[1] - p[1] * q[0]
    return -1 if s > 0 else 1 if s < 0 else 0


def deltas(n):
    """合計が 0 になる n 個の数（座標の幅が 2X 以下）"""
    v = sorted(random.randint(0, 2 * X) for _ in range(n))
    up, down = [v[0]], [v[0]]
    for x in v[1:-1]:
        (up if random.random() < 0.5 else down).append(x)
    up.append(v[-1])
    down.append(v[-1])
    d = [up[i + 1] - up[i] for i in range(len(up) - 1)] + [down[i] - down[i + 1] for i in range(len(down) - 1)]
    random.shuffle(d)
    return d


def polygon(n):
    vec = {}
    for dx, dy in zip(deltas(n), deltas(n)):
        if dx or dy:
            g = gcd(dx, dy)
            k = (dx // g, dy // g)
            vec[k] = vec.get(k, 0) + g  # 同じ向きの辺は 1 本にまとめる
    es = sorted(((x * g, y * g) for (x, y), g in vec.items()), key=cmp_to_key(cmp))
    pts = []
    x = y = 0
    for dx, dy in es:
        pts.append((x, y))
        x += dx
        y += dy
    mx = min(p[0] for p in pts)
    my = min(p[1] for p in pts)
    s = random.randrange(len(pts))
    pts = [(p[0] - mx - X, p[1] - my - X) for p in pts]
    return pts[s:] + pts[:s]


tri = [(-X, -X), (X, -X), (X, X)]
rect = [(-X, -X), (X, -X), (X, X), (-X, X)]
if kind == 'random':
    P, R = polygon(100000), polygon(100000)
elif kind == 'same shape':
    P = polygon(100000)
    R = P[len(P) // 3:] + P[:len(P) // 3]
elif kind == 'many vs triangle':
    P, R = polygon(100000), tri
elif kind == 'triangle vs many':
    P, R = tri, polygon(100000)
else:
    s = random.randrange(4)
    P, R = rect, rect[s:] + rect[:s]
print(len(P), len(R))
print('\n'.join(f'{x} {y}' for x, y in P + R))
print(f'N={len(P)}, M={len(R)}, {kind}', file=sys.stderr)
