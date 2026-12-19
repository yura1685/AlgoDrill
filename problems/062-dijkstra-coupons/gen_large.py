import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, K=10', 'long path, K=10', 'dense on 250 vertices, K=10', 'random, K=0', 'small costs, K=10']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 30000
K = 0 if 'K=0' in kind else 10
C = 10 if kind.startswith('small') else 10**9 // 2
E = []
if kind.startswith('long path'):
    E = [(v, v + 1) for v in range(1, N)] + [(1, N)]
elif kind.startswith('dense'):
    while len(E) < M:
        E.append(tuple(random.sample(range(1, 251), 2)))
    E[0] = (250, N)
    for v in range(251, N):
        E[v - 250] = (v, v + 1)
else:
    for v in range(2, N + 1):
        E.append((random.randint(max(1, v - 10), v - 1), v))
    while len(E) < M:
        E.append(tuple(random.sample(range(1, N + 1), 2)))
E = E[:M]
random.shuffle(E)
out = [f'{N} {len(E)} {K}']
for u, v in E:
    out.append(f'{u} {v} {2 * random.randint(1, C)}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
