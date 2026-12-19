import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree + extra edges', 'path', 'cycle', 'cycles on a path', 'doubled path']
kind = CASES[seed % len(CASES)]
N = 200000
E = []
if kind == 'random tree + extra edges':
    N = 199001  # 木の辺 N - 1 本と追加の 1000 本で、M がちょうど 2 * 10^5 になる
    for v in range(1, N):
        E.append((random.randrange(v), v))
    for _ in range(1000):
        E.append(tuple(random.sample(range(N), 2)))
elif kind == 'path':
    E = [(v - 1, v) for v in range(1, N)]
elif kind == 'cycle':
    E = [(v - 1, v) for v in range(1, N)] + [(N - 1, 0)]
elif kind == 'cycles on a path':  # 閉路と橋が交互に並ぶ
    N = 150000
    E = [(v - 1, v) for v in range(1, N)]
    for v in range(0, N - 3, 6):
        E.append((v, v + 3))
else:
    N = 100001
    E = [(v - 1, v) for v in range(1, N)] * 2
perm = list(range(1, N + 1))
random.shuffle(perm)
random.shuffle(E)
out = [f'{N} {len(E)}']
for u, v in E:
    if random.random() < 0.5:
        u, v = v, u
    out.append(f'{perm[u]} {perm[v]}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
