import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small rectangles', 'grid of strips', 'nested', 'same rectangle']
EXTRA = [0, 1, 2]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 50000
X = 10**9
out = [str(N)]
for i in range(N):
    if kind == 'random':
        x1, x2 = sorted(random.sample(range(X + 1), 2))
        y1, y2 = sorted(random.sample(range(X + 1), 2))
    elif kind == 'small rectangles':
        x1, y1 = random.randint(0, X - 1000), random.randint(0, X - 1000)
        x2, y2 = x1 + random.randint(1, 1000), y1 + random.randint(1, 1000)
    elif kind == 'grid of strips':  # 縦長と横長の細い長方形が交差する
        a = random.randint(0, X - 10)
        if i % 2:
            x1, x2, y1, y2 = a, a + random.randint(1, 10), 0, X
        else:
            x1, x2, y1, y2 = 0, X, a, a + random.randint(1, 10)
    elif kind == 'nested':
        d = i * 9000
        x1, y1, x2, y2 = d, d, X - d, X - d
    else:
        x1, y1, x2, y2 = 0, 0, X, X
    out.append(f'{x1} {y1} {x2} {y2}')
print('\n'.join(out))
print(f'N={N}, {kind}', file=sys.stderr)
