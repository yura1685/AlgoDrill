import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all max', 'random', 'K=1', 'small K']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
Q = 2000
X = 10**6
out = [str(Q)]
for _ in range(Q):
    if kind == 'all max':
        n, m, k = X, X, X
    elif kind == 'random':
        n, m, k = random.randint(1, X), random.randint(1, X), random.randint(1, X)
    elif kind == 'K=1':
        n, m, k = random.randint(X // 2, X), random.randint(X // 2, X), 1
    else:
        n, m, k = random.randint(X // 2, X), random.randint(X // 2, X), random.randint(1, 100)
    out.append(f'{n} {m} {k}')
print('\n'.join(out))
print(f'Q={Q}, {kind}', file=sys.stderr)
