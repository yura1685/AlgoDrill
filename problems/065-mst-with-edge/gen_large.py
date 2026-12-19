import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all equal weights', 'path + extras', 'small weights', 'tree only']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 100000
X = {'all equal weights': 1, 'small weights': 3}.get(kind, 10**9)
E = []
for v in range(2, N + 1):
    p = v - 1 if kind == 'path + extras' else random.randint(1, v - 1)
    E.append((p, v, random.randint(1, X)))
if kind == 'tree only':
    M = N - 1
while len(E) < M:
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, X)))
random.shuffle(E)
perm = list(range(1, N + 1))
random.shuffle(perm)
perm = [0] + perm
print(N, len(E))
print('\n'.join(f'{perm[u]} {perm[v]} {w}' for u, v, w in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
