import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all 10^6', 'many divisors', 'all 1']
EXTRA = [0, 2]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'random':
    A = [random.randint(1, 10**6) for _ in range(N)]
elif kind == 'all 10^6':
    A = [10**6] * N
elif kind == 'many divisors':
    A = [random.choice([720720, 831600, 942480, 982800, 997920]) for _ in range(N)]
else:
    A = [1] * N
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
