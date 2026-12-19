import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'A increasing', 'A decreasing', 'zigzag', 'W=1']
EXTRA = [0, 1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
X = 10**9
if kind == 'random':
    A = [random.randint(-X, X) for _ in range(N)]
elif kind == 'A increasing':
    A = sorted(random.randint(-X, X) for _ in range(N))
elif kind == 'A decreasing':
    A = sorted((random.randint(-X, X) for _ in range(N)), reverse=True)
else:
    A = [(X - i * 5000) * (1 if i % 2 else -1) for i in range(N)]
if kind == 'W=1':
    W = [1] * N
else:
    W = [random.randint(1, X) for _ in range(N)]
print(N)
print(*A)
print(*W)
print(f'N={N}, {kind}', file=sys.stderr)
