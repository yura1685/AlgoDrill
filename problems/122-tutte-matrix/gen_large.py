import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['complete graph', 'sparse random', 'dense random', 'disjoint triangles', 'odd cliques around a small core', 'odd cycle', 'star']
EXTRA = [1, 2, 4]  # 8 件目以降は、乱数で中身が変わる種類を繰り返す
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 500
E = set()
if kind == 'complete graph':
    E = {(i, j) for i in range(N) for j in range(i + 1, N)}
elif kind == 'sparse random':
    while len(E) < 600:
        E.add(tuple(sorted(random.sample(range(N), 2))))
elif kind == 'dense random':
    E = {(i, j) for i in range(N) for j in range(i + 1, N) if random.random() < 0.5}
elif kind == 'disjoint triangles':
    for i in range(0, N - 2, 3):
        E |= {(i, i + 1), (i + 1, i + 2), (i, i + 2)}
elif kind == 'odd cliques around a small core':
    core = 20
    v = core
    while v < N:
        k = min(N - v, random.choice([1, 3, 5, 7, 9, 15]))
        E |= {(i, j) for i in range(v, v + k) for j in range(i + 1, v + k)}
        for _ in range(5):
            E.add((random.randrange(core), random.randrange(v, v + k)))
        v += k
elif kind == 'odd cycle':
    N = 499
    E = {(i, i + 1) for i in range(N - 1)} | {(0, N - 1)}
else:
    E = {(0, i) for i in range(1, N)}
perm = list(range(1, N + 1))
random.shuffle(perm)
E = [tuple(sorted((perm[a], perm[b]))) for a, b in E]
random.shuffle(E)
print(N, len(E))
for u, v in E:
    print(u, v)
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
