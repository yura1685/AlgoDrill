import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'long chain', 'big cycle', 'self loops', 'star into one vertex', 'no edges']
EXTRA = [0, 1, 2, 3, 4]  # 7 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = M = 200000
if kind == 'random':
    E = [(random.randint(1, N), random.randint(1, N)) for _ in range(M)]
elif kind == 'long chain':
    E = [(v, v + 1) for v in range(1, N)]
elif kind == 'big cycle':
    E = [(v, v % N + 1) for v in range(1, N + 1)]
elif kind == 'self loops':
    E = [(v, v) for v in range(1, N + 1, 2)] + [(v, v - 1) for v in range(2, N + 1, 2)]
elif kind == 'star into one vertex':
    E = [(v, 1) for v in range(2, N + 1)] + [(1, 2)]
else:
    E = []
perm = list(range(1, N + 1))
random.shuffle(perm)
perm = [0] + perm
random.shuffle(E)
print(N, len(E))
print('\n'.join(f'{perm[u]} {perm[v]}' for u, v in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
