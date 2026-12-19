import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree', 'path', 'star', 'caterpillar', 'binary tree']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
X = 10**9
par = [0, 0]
for i in range(2, N + 1):
    if kind == 'random tree':
        par.append(random.randint(1, i - 1))
    elif kind == 'path':
        par.append(i - 1)
    elif kind == 'star':
        par.append(1)
    elif kind == 'caterpillar':
        par.append(i - 1 if i <= N // 2 else random.randint(1, N // 2))
    else:
        par.append(i // 2)
# 頂点番号と辺の向き・順番をシャッフルする
perm = list(range(1, N + 1))
random.shuffle(perm)
perm = [0] + perm
edges = []
for i in range(2, N + 1):
    u, v = perm[par[i]], perm[i]
    if random.random() < 0.5:
        u, v = v, u
    edges.append(f'{u} {v} {random.randint(1, X)}')
random.shuffle(edges)
print(N)
print(*[random.randint(1, X) for _ in range(N)])
print('\n'.join(edges))
print(f'N={N}, {kind}', file=sys.stderr)
