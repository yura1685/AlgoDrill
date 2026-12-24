import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'dense', 'long path with parallel edges', 'grid-like DAG', 'path with detours']
kind = CASES[seed % len(CASES)]
N, M, K = 50000, 100000, 10
W = 10**9
E = []
if kind == 'random':
    for v in range(2, N + 1):
        E.append((random.randint(max(1, v - 100), v - 1), v, random.randint(1, W)))
    while len(E) < M:
        E.append((random.randint(1, N), random.randint(1, N), random.randint(1, W)))
elif kind == 'dense':
    N = 400
    while len(E) < M:
        E.append((random.randint(1, N), random.randint(1, N), random.randint(1, W)))
elif kind == 'long path with parallel edges':
    for v in range(1, N):
        E.append((v, v + 1, W))
        E.append((v, v + 1, W - random.randint(0, 1)))
elif kind == 'grid-like DAG':
    side = 223
    N = side * side
    for i in range(side):
        for j in range(side):
            v = i * side + j + 1
            if j + 1 < side:
                E.append((v, v + 1, random.randint(1, 10)))
            if i + 1 < side:
                E.append((v, v + side, random.randint(1, 10)))
else:
    for v in range(1, N):
        E.append((v, v + 1, random.randint(1, 1000)))
    while len(E) < M:
        a, b = random.randint(1, N), random.randint(1, N)
        E.append((a, b, 1000 * abs(a - b) + 1))
random.shuffle(E)
print(N, len(E), K)
print('\n'.join(f'{u} {v} {w}' for u, v, w in E))
print(f'N={N}, M={len(E)}, K={K}, {kind}', file=sys.stderr)
