import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'small values', 'all max', 'powers of two']
EXTRA = [0, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 100000
X = 10**8
if kind == 'random':
    A = [random.randint(0, X) for _ in range(N)]
elif kind == 'all same':
    A = [12345678] * N
elif kind == 'small values':
    A = [random.randint(0, 7) for _ in range(N)]
elif kind == 'all max':
    A = [X] * N
else:
    A = [1 << random.randint(0, 26) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
