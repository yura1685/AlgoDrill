import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random sparse', 'big even cycle', 'odd cycle', 'many small components', 'no edges']
EXTRA = [0, 1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
E = set()
if kind == 'random sparse':
    while len(E) < 100000:
        E.add(tuple(sorted(random.sample(range(1, N + 1), 2))))
elif kind in ('big even cycle', 'odd cycle'):
    n = N if kind == 'big even cycle' else N - 1
    perm = random.sample(range(1, N + 1), n)
    for i in range(n):
        E.add(tuple(sorted((perm[i], perm[(i + 1) % n]))))
elif kind == 'many small components':  # 2 部グラフの成分（パス）がたくさん
    for v in range(1, N, 4):
        for d in range(3):
            if v + d + 1 <= N:
                E.add((v + d, v + d + 1))
E = list(E)
random.shuffle(E)
print(N, len(E))
print('\n'.join(f'{u} {v}' for u, v in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
