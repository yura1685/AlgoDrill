import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'few bits', 'all zero', 'all 2^20-1']
EXTRA = [0, 1]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'random':
    A = [random.randrange(1 << 20) for _ in range(N)]
elif kind == 'few bits':
    A = [random.randrange(1 << 20) & random.randrange(1 << 20) & random.randrange(1 << 20) for _ in range(N)]
elif kind == 'all zero':
    A = [0] * N
else:
    A = [(1 << 20) - 1] * N
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
