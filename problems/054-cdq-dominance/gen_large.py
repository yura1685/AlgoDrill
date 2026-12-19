import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'small range', 'increasing chain', 'decreasing']
EXTRA = [0, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 50000
X = 10**9
out = [str(N)]
for i in range(N):
    if kind == 'random':
        p = (random.randint(1, X), random.randint(1, X), random.randint(1, X))
    elif kind == 'all same':
        p = (7, 7, 7)
    elif kind == 'small range':
        p = (random.randint(1, 5), random.randint(1, 5), random.randint(1, 5))
    elif kind == 'increasing chain':
        p = (i + 1, 2 * i + 1, 3 * i + 1)
    else:
        p = (N - i, random.randint(1, X), random.randint(1, X))
    out.append('%d %d %d' % p)
print('\n'.join(out))
print(f'N={N}, {kind}', file=sys.stderr)
