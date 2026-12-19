import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'one chain', 'antichain', 'all same point', 'small range']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
X = 10**9
if kind == 'random':
    P = [(random.randint(0, X), random.randint(0, X)) for _ in range(N)]
elif kind == 'one chain':
    P = [(i * 5000, i * 5000) for i in range(N)]
elif kind == 'antichain':
    P = [(i * 5000, X - i * 5000) for i in range(N)]
elif kind == 'all same point':
    P = [(7, 7)] * N
else:
    P = [(random.randint(0, 10), random.randint(0, 10)) for _ in range(N)]
random.shuffle(P)
print(N)
print('\n'.join(f'{x} {y}' for x, y in P))
print(f'N={N}, {kind}', file=sys.stderr)
