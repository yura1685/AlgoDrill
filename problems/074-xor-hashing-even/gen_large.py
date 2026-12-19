import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['distinct', 'few values', 'all same', 'pairs (every value twice)', 'random']
EXTRA = [0, 1, 3, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'distinct':
    A = random.sample(range(1, 10**9 + 1), N)
elif kind == 'few values':
    A = [random.choice([1, 2, 3, 10**9]) for _ in range(N)]
elif kind == 'all same':
    A = [1] * N
elif kind == 'pairs (every value twice)':
    half = random.sample(range(1, 10**9 + 1), N // 2)
    A = half + half
    random.shuffle(A)
else:
    A = [random.randint(1, 1000) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
