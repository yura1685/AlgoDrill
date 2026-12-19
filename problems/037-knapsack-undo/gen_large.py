import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all 1', 'all 3000']
EXTRA = [0, 1]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = M = 3000
A = {'random': lambda: random.randint(1, 3000), 'small values': lambda: random.randint(1, 10),
     'all 1': lambda: 1, 'all 3000': lambda: 3000}[kind]
print(N, M)
print(*[A() for _ in range(N)])
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
