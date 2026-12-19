import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'small values', 'distinct']
EXTRA = [0, 2, 3]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = X = 200000
if kind == 'random':
    A = [random.randint(1, X) for _ in range(N)]
elif kind == 'all same':
    A = [100000] * N
elif kind == 'small values':
    A = [random.randint(1, 10) for _ in range(N)]
else:
    A = random.sample(range(1, X + 1), N)
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
