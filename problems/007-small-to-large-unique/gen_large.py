import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree, many colors', 'path, distinct colors', 'star, few colors', 'broom, all same', 'binary tree']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind.startswith('random'):
    P = [random.randint(1, v - 1) for v in range(2, N + 1)]
    C = [random.randint(1, 10**9) for _ in range(N)]
elif kind.startswith('path'):
    P = list(range(1, N))
    C = random.sample(range(1, 10**9), N)
elif kind.startswith('star'):
    P = [1] * (N - 1)
    C = [random.randint(1, 3) for _ in range(N)]
elif kind.startswith('broom'):
    P = [v - 1 if v <= N // 2 else N // 2 for v in range(2, N + 1)]
    C = [7] * N
else:
    P = [v // 2 for v in range(2, N + 1)]
    C = [random.randint(1, N) for _ in range(N)]
print(N)
print(*C)
print(*P)
print(f'N={N}, {kind}', file=sys.stderr)
