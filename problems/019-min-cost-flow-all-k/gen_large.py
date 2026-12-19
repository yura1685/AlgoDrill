import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'positive', 'negative', 'all zero', 'small values']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
H = W = 100
X = 10**9
lo, hi = {'random': (-X, X), 'positive': (1, X), 'negative': (-X, -1), 'all zero': (0, 0),
          'small values': (-3, 3)}[kind]
print(H, W)
for _ in range(H):
    print(*(random.randint(lo, hi) for _ in range(W)))
print(f'H={H}, W={W}, {kind}', file=sys.stderr)
