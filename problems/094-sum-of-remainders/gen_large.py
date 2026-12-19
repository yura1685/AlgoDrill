import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
X = 10**12
CASES = [(X, X), (X, 1), (1, X), (random.randint(1, X), random.randint(1, X)), (999999999989, X - 1)]
EXTRA = [3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
N, M = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
print(N, M)
print(f'N={N}, M={M}', file=sys.stderr)
