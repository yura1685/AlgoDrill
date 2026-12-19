import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'feasible (positive weights)', 'long chain with negative weights', 'negative cycle', 'self loops']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = M = 2000
X = 10**9
E = []
if kind == 'random':
    E = [(random.randint(1, N), random.randint(1, N), random.randint(-X, X)) for _ in range(M)]
elif kind == 'feasible (positive weights)':
    E = [(random.randint(1, N), random.randint(1, N), random.randint(0, X)) for _ in range(M)]
elif kind == 'long chain with negative weights':  # Bellman-Ford の更新回数が多くなる
    E = [(v + 1, v, random.randint(-X, -1)) for v in range(1, N)] + [(1, N, X)]
    E.reverse()
elif kind == 'negative cycle':
    E = [(v, v % N + 1, -1) for v in range(1, N + 1)]
else:
    E = [(v, v, random.randint(0, X)) for v in range(1, N)] + [(1, N, 5)]
print(N, len(E))
print('\n'.join(f'{u} {v} {w}' for u, v, w in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
