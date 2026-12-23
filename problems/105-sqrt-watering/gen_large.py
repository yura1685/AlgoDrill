import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random m', 'small m', 'm around sqrt(N)', 'm = 1', 'small m first, then questions']
kind = CASES[seed % len(CASES)]
N = Q = 200000
out = [f'{N} {Q}']
for j in range(Q):
    if kind == 'small m first, then questions':
        add = j < 1000
    else:
        add = random.random() < 0.5
    if add and j < Q - 1:
        if kind == 'random m':
            m = random.randint(1, N)
        elif kind == 'small m':
            m = random.randint(1, 1000)
        elif kind == 'm around sqrt(N)':
            m = random.randint(400, 500)
        elif kind == 'm = 1':
            m = 1
        else:
            m = j % 1000 + 1
        out.append(f'1 {m} {random.randrange(m)} {random.randint(1, 10**9)}')
    else:
        out.append(f'2 {random.randint(1, N)}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
