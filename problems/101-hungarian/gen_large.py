import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all equal', 'C = i * j', 'C = (i - j)^2']
EXTRA = [0, 1]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200
print(N)
for i in range(N):
    if kind == 'random':
        row = [random.randint(0, 10**9) for _ in range(N)]
    elif kind == 'small values':
        row = [random.randint(0, 3) for _ in range(N)]
    elif kind == 'all equal':
        row = [10**9] * N
    elif kind == 'C = i * j':
        row = [(i + 1) * (j + 1) * 25000 for j in range(N)]
    else:
        row = [(i - j) ** 2 * 25000 for j in range(N)]
    print(*row)
print(f'N={N}, {kind}', file=sys.stderr)
