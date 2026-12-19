import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'distinct', 'few values', 'whole range queries']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 200000
if kind == 'all same':
    A = [1] * N
elif kind == 'distinct':
    A = random.sample(range(1, N + 1), N)
elif kind == 'few values':
    A = [random.randint(1, 10) for _ in range(N)]
else:
    A = [random.randint(1, N) for _ in range(N)]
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
