import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'increasing', 'decreasing', 'all same', 'small values']
EXTRA = [0, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'random':
    A = [random.randint(1, 10**9) for _ in range(N)]
elif kind == 'increasing':
    A = list(range(1, N + 1))
elif kind == 'decreasing':
    A = list(range(10**9, 10**9 - N, -1))
elif kind == 'all same':
    A = [10**9] * N
else:
    A = [random.randint(1, 3) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
