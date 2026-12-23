import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'grid', 'clusters', 'path plus random edges', 'unit capacities']
kind = CASES[seed % len(CASES)]
N, M, Q = 150, 2000, 100000
C = 10**6
E = []
if kind == 'grid':
    for i in range(10):
        for j in range(15):
            v = i * 15 + j
            if i:
                E.append((v - 15, v, random.randint(1, C)))
            if j:
                E.append((v - 1, v, random.randint(1, C)))
elif kind == 'clusters':
    while len(E) < M:
        a, b = random.sample(range(N), 2)
        if a // 15 == b // 15:
            E.append((a, b, random.randint(1, C)))
        elif random.random() < 0.05:
            E.append((a, b, random.randint(1, 1000)))
elif kind == 'path plus random edges':
    for v in range(1, N):
        E.append((v - 1, v, C))
    while len(E) < M:
        a, b = random.sample(range(N), 2)
        E.append((a, b, random.randint(1, 100)))
else:
    while len(E) < M:
        a, b = random.sample(range(N), 2)
        E.append((a, b, 1 if kind == 'unit capacities' else random.randint(1, C)))
perm = list(range(1, N + 1))
random.shuffle(perm)
random.shuffle(E)
out = [f'{N} {len(E)} {Q}'] + [f'{perm[a]} {perm[b]} {c}' for a, b, c in E]
for _ in range(Q):
    a = random.randint(1, N)
    b = random.randint(1, N - 1)
    out.append(f'{a} {b + (b >= a)}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, Q={Q}, {kind}', file=sys.stderr)
