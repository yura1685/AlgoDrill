import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'increasing', 'small values', 'whole range queries']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 50000
X = 10**9
if kind == 'all same':
    A = [-X] * N
elif kind == 'increasing':
    A = list(range(-N, 0))
elif kind == 'small values':
    A = [random.randint(-3, 3) for _ in range(N)]
else:
    A = [random.randint(-X, X) for _ in range(N)]
out = [f'{N} {Q}', ' '.join(map(str, A))]
for _ in range(Q):
    if kind == 'whole range queries':
        l, r = random.randint(1, 10), random.randint(N - 10, N)
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
    out.append(f'{l} {r} {random.randint(1, r - l + 1)}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
