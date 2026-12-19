import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, K=20', 'few values, K=20', 'all same, K=20', 'random, K=1', 'distinct, K=10']
EXTRA = [0, 1, 3, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 10000
K = int(kind.split('K=')[1])
if kind.startswith('random'):
    A = [random.randint(1, N) for _ in range(N)]
elif kind.startswith('few'):
    A = [random.randint(1, 5) for _ in range(N)]
elif kind.startswith('all same'):
    A = [1] * N
else:
    A = random.sample(range(1, N + 1), N)
print(N, K)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
