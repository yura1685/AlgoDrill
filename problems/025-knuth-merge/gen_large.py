import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all equal', 'increasing', 'small values']
EXTRA = [0, 3]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 2000
if kind == 'random':
    A = [random.randint(1, 10**9) for _ in range(N)]
elif kind == 'all equal':
    A = [10**9] * N
elif kind == 'increasing':
    A = [i * 400000 + 1 for i in range(N)]
else:
    A = [random.randint(1, 5) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
