import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['two values', 'all distinct', 'one value about half', 'blocks of equal values', 'all equal']
kind = CASES[seed % len(CASES)]
N = Q = 200000
if kind == 'two values':
    A = [random.choice([1, 10**9]) for _ in range(N)]
elif kind == 'all distinct':
    A = random.sample(range(1, 10**9 + 1), N)
elif kind == 'one value about half':
    A = [7 if random.random() < 0.5 else random.randint(1, 10**9) for _ in range(N)]
elif kind == 'blocks of equal values':
    A = []
    while len(A) < N:
        A += [random.randint(1, 5)] * random.randint(1, 1000)
    A = A[:N]
else:
    A = [10**9] * N
out = [f'{N} {Q}', ' '.join(map(str, A))]
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N) if random.random() < 0.7 else min(N, l + random.randint(0, 20))
    out.append(f'{l} {r}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
