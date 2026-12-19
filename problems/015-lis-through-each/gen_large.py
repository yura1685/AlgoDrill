import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'permutation', 'increasing', 'decreasing', 'few values']
EXTRA = [0, 1, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'random':
    A = [random.randint(1, 10**9) for _ in range(N)]
elif kind == 'permutation':
    A = random.sample(range(1, N + 1), N)
elif kind == 'increasing':
    A = list(range(1, N + 1))
elif kind == 'decreasing':
    A = list(range(N, 0, -1))
else:
    A = [random.randint(1, 5) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
