import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, consistent', 'random, some contradictions', 'chain merges', 'few vertices']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 200000
if kind == 'few vertices':
    N = 2
h = [random.randint(-10**8, 10**8) for _ in range(N + 1)]
out = [f'{N} {Q}']
for j in range(Q):
    if kind == 'chain merges' and j < N - 1:
        a, b = j + 1, j + 2
    else:
        a, b = random.randint(1, N), random.randint(1, N)
    if random.random() < 0.5 or (kind == 'chain merges' and j < N - 1):
        d = h[b] - h[a]
        if kind == 'random, some contradictions' and random.random() < 0.1:
            d = random.randint(-10**9, 10**9)
        d = max(-10**9, min(10**9, d))
        out.append(f'1 {a} {b} {d}')
    else:
        out.append(f'2 {a} {b}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
