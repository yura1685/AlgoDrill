import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['no edges', 'spanning tree', 'random forest', 'path', 'many small trees']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 200000
edges = []
for v in range(2, N + 1):
    if kind == 'spanning tree':
        edges.append((random.randint(1, v - 1), v))
    elif kind == 'random forest' and random.random() < 0.5:
        edges.append((random.randint(1, v - 1), v))
    elif kind == 'path':
        edges.append((v - 1, v))
    elif kind == 'many small trees' and v % 3:
        edges.append((v - 1, v))
perm = list(range(1, N + 1))
random.shuffle(perm)
edges = [tuple(sorted((perm[a - 1], perm[b - 1]))) for a, b in edges]
random.shuffle(edges)
print(N, len(edges))
print('\n'.join(f'{a} {b}' for a, b in edges))
print(f'N={N}, M={len(edges)}, {kind}', file=sys.stderr)
