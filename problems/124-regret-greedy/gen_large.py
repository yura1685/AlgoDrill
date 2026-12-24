import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'increasing', 'even positions are better', 'all equal', 'all negative', 'odd N, mountain']
EXTRA = [0, 2, 4]  # 7 件目以降は、乱数で中身が変わる種類を繰り返す
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
X = 10**9
if kind == 'random':
    A = [random.randint(-X, X) for _ in range(N)]
elif kind == 'increasing':
    A = sorted(random.randint(1, X) for _ in range(N))
elif kind == 'even positions are better':
    A = [random.randint(X // 2, X) if i % 2 else random.randint(1, X // 2) for i in range(N)]
elif kind == 'all equal':
    A = [X] * N
elif kind == 'all negative':
    A = [random.randint(-X, -1) for _ in range(N)]
else:
    N = 199999
    A = [X - abs(i - N // 2) for i in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
