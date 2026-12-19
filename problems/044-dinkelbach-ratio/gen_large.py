import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'K=1', 'K=N', 'small values', 'A=0']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 100000
X = 10**6
K = {'K=1': 1, 'K=N': N}.get(kind) or random.randint(1, N)
out = [f'{N} {K}']
for _ in range(N):
    if kind == 'small values':
        a, b = random.randint(0, 3), random.randint(1, 3)
    elif kind == 'A=0':
        a, b = 0, random.randint(1, X)
    else:
        a, b = random.randint(0, X), random.randint(1, X)
    out.append(f'{a} {b}')
print('\n'.join(out))
print(f'N={N}, K={K}' + ('' if kind.startswith('K=') else f', {kind}'), file=sys.stderr)
