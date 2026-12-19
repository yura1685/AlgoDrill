import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree + extra edges', 'path', 'cycle', 'chain of cycles', 'doubled path']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
E = []
if kind == 'random tree + extra edges':
    for v in range(1, N):
        E.append((random.randrange(v), v))
    while len(E) < 200000:
        E.append(tuple(random.sample(range(N), 2)))
elif kind == 'path':
    E = [(v - 1, v) for v in range(1, N)]
elif kind == 'cycle':
    E = [(v - 1, v) for v in range(1, N)] + [(N - 1, 0)]
elif kind == 'chain of cycles':  # 長さ 4 の閉路が 1 点ずつでつながる
    E = [(v - 1, v) for v in range(1, N)]
    for v in range(0, N - 3, 3):
        if len(E) < 200000:
            E.append((v, v + 3))
else:
    N = 100001
    E = [(v - 1, v) for v in range(1, N)] * 2
perm = list(range(N))
random.shuffle(perm)
random.shuffle(E)
out = [f'{N} {len(E)}']
for u, v in E:
    if random.random() < 0.5:
        u, v = v, u
    out.append(f'{perm[u] + 1} {perm[v] + 1}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
