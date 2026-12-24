import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree', 'path', 'chain of triangles', 'random connected graph', 'one big cycle', 'star', 'dense', 'cactus-like']
kind = CASES[seed % len(CASES)]
N, Q = 200000, 200000
MAXM = 200000
E = set()
if kind == 'random tree':
    for v in range(1, N):
        E.add((random.randrange(v), v))
elif kind == 'path':
    for v in range(1, N):
        E.add((v - 1, v))
elif kind == 'chain of triangles':
    N = 133333
    for v in range(2, N, 2):
        E |= {(v - 2, v - 1), (v - 1, v), (v - 2, v)}
elif kind == 'random connected graph':
    N = 150000
    for v in range(1, N):
        E.add((random.randint(max(0, v - 1000), v - 1), v))
    while len(E) < MAXM:
        v = random.randrange(1, N)
        E.add((random.randint(max(0, v - 5), v - 1), v))
elif kind == 'one big cycle':
    for v in range(1, N):
        E.add((v - 1, v))
    E.add((0, N - 1))
elif kind == 'star':
    for v in range(1, N):
        E.add((0, v))
elif kind == 'dense':
    N = 700
    for v in range(1, N):
        E.add((v - 1, v))
    while len(E) < MAXM:
        a, b = sorted(random.sample(range(N), 2))
        E.add((a, b))
else:
    N = 160000
    v = 1
    while v < N:
        k = min(N - v, random.randint(1, 8))
        top = random.randint(max(0, v - 50), v - 1)
        ring = [top] + list(range(v, v + k))
        for i in range(k):
            E.add((ring[i], ring[i + 1]))
        if k >= 2 and len(E) + (N - v - k) < MAXM:
            E.add((top, ring[-1]))
        v += k
perm = list(range(1, N + 1))
random.shuffle(perm)
E = [(perm[a], perm[b]) if random.random() < 0.5 else (perm[b], perm[a]) for a, b in E]
random.shuffle(E)
out = [f'{N} {len(E)} {Q}'] + [f'{a} {b}' for a, b in E]
for _ in range(Q):
    a = random.randint(1, N)
    b = random.randint(1, N - 1)
    out.append(f'{a} {b + (b >= a)}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, Q={Q}, {kind}', file=sys.stderr)
