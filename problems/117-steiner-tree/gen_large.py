import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'grid', 'path', 'star of long legs', 'equal weights']
kind = CASES[seed % len(CASES)]
N, M, K = 1000, 5000, 10
W = 10**9
E = []
if kind == 'grid':
    H, L = 25, 40
    for i in range(H):
        for j in range(L):
            if i:
                E.append((i * L + j - L, i * L + j, random.randint(1, W)))
            if j:
                E.append((i * L + j - 1, i * L + j, random.randint(1, W)))
elif kind == 'path':
    for v in range(1, N):
        E.append((v - 1, v, W))
elif kind == 'star of long legs':
    for v in range(1, N):
        E.append((v - 10 if v > 10 else 0, v, random.randint(1, 1000)))
else:
    for v in range(1, N):
        E.append((random.randrange(v), v, 1 if kind == 'equal weights' else random.randint(1, W)))
if kind != 'grid':
    while len(E) < M:
        a, b = random.sample(range(N), 2)
        E.append((a, b, 1 if kind == 'equal weights' else W))
perm = list(range(1, N + 1))
random.shuffle(perm)
random.shuffle(E)
print(N, len(E), K)
print('\n'.join(f'{perm[a]} {perm[b]} {w}' for a, b, w in E))
print(f'N={N}, M={len(E)}, K={K}, {kind}', file=sys.stderr)
