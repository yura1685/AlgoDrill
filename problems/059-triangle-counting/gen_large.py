import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random sparse', 'dense on 632 vertices', 'star + random', 'complete bipartite-like']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M = 200000, 200000
E = set()
if kind == 'random sparse':
    while len(E) < M:
        u, v = sorted(random.sample(range(1, N + 1), 2))
        E.add((u, v))
elif kind == 'dense on 632 vertices':  # 三角形がとても多い
    vs = random.sample(range(1, N + 1), 632)
    for i in range(632):
        for j in range(i + 1, 632):
            E.add((min(vs[i], vs[j]), max(vs[i], vs[j])))
elif kind == 'star + random':  # 次数がとても大きい頂点がある
    for v in range(2, N + 1):
        E.add((1, v))
    while len(E) < M:
        u, v = sorted(random.sample(range(2, N + 1), 2))
        E.add((u, v))
    E = set(list(E)[:M])
else:
    A = list(range(1, 448))
    B = list(range(448, 895))
    for a in A:
        for b in B:
            if len(E) < M:
                E.add((a, b))
E = list(E)
random.shuffle(E)
print(N, len(E))
print('\n'.join(f'{u} {v}' for u, v in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
