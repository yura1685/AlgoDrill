import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(99991, 'random'), (2, 'random'), (99991, 'K > N sometimes'), (3, 'N = K')]
if seed >= 10:
    sys.exit()
p, kind = CASES[seed % len(CASES)]
T = 100000
X = 10**18
out = [f'{p} {T}']
for _ in range(T):
    N = random.randint(0, X)
    if kind == 'random':
        K = random.randint(0, N)
    elif kind == 'K > N sometimes':
        K = random.randint(0, X)
    else:
        K = N
    out.append(f'{N} {K}')
print('\n'.join(out))
print(f'p={p}, T={T}, {kind}', file=sys.stderr)
