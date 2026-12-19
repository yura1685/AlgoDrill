import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'one big cycle', 'long chain (DAG)', 'chain of small cycles', 'self loops']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 200000
if kind == 'random':
    E = [(random.randint(1, N), random.randint(1, N)) for _ in range(M)]
elif kind == 'one big cycle':
    E = [(v, v % N + 1) for v in range(1, N + 1)]
elif kind == 'long chain (DAG)':
    E = [(v, v + 1) for v in range(1, N)] + [(1, N)]
elif kind == 'chain of small cycles':
    E = [(v, v + 1) for v in range(1, N)]
    E += [(v + 2, v) for v in range(1, N - 2, 3)]
    E = E[:M]
else:
    E = [(v, v) for v in range(1, N + 1)]
perm = list(range(1, N + 1))
random.shuffle(perm)
perm = [0] + perm
random.shuffle(E)
W = [random.choice([0, random.randint(0, 10**9)]) for _ in range(N)]
out = [f'{N} {len(E)}', ' '.join(map(str, W))]
out += [f'{perm[u]} {perm[v]}' for u, v in E]
print('\n'.join(out))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
