import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all zero', 'powers of two', 'whole range queries']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 200000
if kind == 'small values':
    A = [random.randrange(16) for _ in range(N)]
elif kind == 'all zero':
    A = [0] * N
elif kind == 'powers of two':
    A = [1 << random.randrange(20) for _ in range(N)]
else:
    A = [random.randrange(1 << 20) for _ in range(N)]
out = [f'{N} {Q}', ' '.join(map(str, A))]
for _ in range(Q):
    if kind == 'whole range queries':
        l, r = random.randint(1, 10), random.randint(N - 10, N)
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
    out.append(f'{l} {r}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
