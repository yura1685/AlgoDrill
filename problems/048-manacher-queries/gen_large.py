import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random ab', 'all a', 'random 26 letters', 'palindromic blocks']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 200000
if kind == 'random ab':
    S = ''.join(random.choice('ab') for _ in range(N))
elif kind == 'all a':
    S = 'a' * N
elif kind == 'random 26 letters':
    S = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(N))
else:
    parts = []
    while sum(map(len, parts)) < N:
        h = ''.join(random.choice('abc') for _ in range(random.randint(1, 500)))
        parts.append(h + h[::-1])
    S = ''.join(parts)[:N]
out = [f'{N} {Q}', S]
for _ in range(Q):
    l = random.randint(1, N)
    out.append(f'{l} {random.randint(l, N)}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
