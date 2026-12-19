import math
import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'near a circle', 'collinear', 'all same point', 'small range']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
X = 10**9
pts = []
for i in range(N):
    if kind == 'random':
        pts.append((random.randint(-X, X), random.randint(-X, X)))
    elif kind == 'near a circle':  # 凸包上の点がとても多くなる
        t = random.random() * 2 * math.pi
        pts.append((round(X * math.cos(t)), round(X * math.sin(t))))
    elif kind == 'collinear':
        t = random.randint(-X // 3, X // 3)
        pts.append((t, 3 * t))
    elif kind == 'all same point':
        pts.append((-X, X))
    else:
        pts.append((random.randint(-3, 3), random.randint(-3, 3)))
print(N)
print('\n'.join(f'{x} {y}' for x, y in pts))
print(f'N={N}, {kind}', file=sys.stderr)
