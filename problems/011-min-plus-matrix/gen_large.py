import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random weights', 'positive weights', 'negative weights']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M, Q = 30, 1000, 300
X = 10**9
lo, hi = {'random weights': (-X, X), 'positive weights': (1, X), 'negative weights': (-X, -1)}[kind]
out = [f'{N} {M} {Q}']
for _ in range(M):
    out.append(f'{random.randint(1, N)} {random.randint(1, N)} {random.randint(lo, hi)}')
for _ in range(Q):
    out.append(f'{random.randint(1, N)} {random.randint(1, N)} {random.choice([random.randint(1, 10**18), 10**18])}')
print('\n'.join(out))
print(f'N={N}, M={M}, Q={Q}, {kind}', file=sys.stderr)
