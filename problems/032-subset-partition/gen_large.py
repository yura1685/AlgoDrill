import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all zero', 'all negative', 'all positive']
EXTRA = [0, 1, 3, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 15
X = 10**9
lo, hi = {'random': (-X, X), 'small values': (-3, 3), 'all zero': (0, 0), 'all negative': (-X, -1),
          'all positive': (1, X)}[kind]
C = [[0] * N for _ in range(N)]
for i in range(N):
    for j in range(i + 1, N):
        C[i][j] = C[j][i] = random.randint(lo, hi)
print(N)
for row in C:
    print(*row)
print(f'N={N}, {kind}', file=sys.stderr)
