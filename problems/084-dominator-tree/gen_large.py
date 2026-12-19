import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'deep (u -> u+1, u+2)', 'chain of diamonds', 'with back edges', 'half unreachable']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M = 100000, 200000
E = []
if kind == 'random':
    E = [(random.randint(1, N), random.randint(1, N)) for _ in range(M)]
elif kind.startswith('deep'):
    for u in range(1, N):
        E.append((u, u + 1))
        if u + 2 <= N:
            E.append((u, u + 2))
elif kind == 'chain of diamonds':  # 1 -> {2, 3} -> 4 -> {5, 6} -> 7 ...
    for u in range(1, N - 2, 3):
        E += [(u, u + 1), (u, u + 2), (u + 1, u + 3), (u + 2, u + 3)]
elif kind == 'with back edges':
    for u in range(1, N):
        E.append((u, u + 1))
    while len(E) < M:
        u = random.randint(2, N)
        E.append((u, random.randint(1, u - 1)))
else:
    for u in range(1, N // 2):
        E.append((u, u + 1))
    while len(E) < M:
        E.append((random.randint(1, N), random.randint(N // 2 + 1, N)))
E = E[:M]
random.shuffle(E)
print(N, len(E))
print('\n'.join(f'{u} {v}' for u, v in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
