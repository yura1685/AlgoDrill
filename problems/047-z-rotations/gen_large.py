import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random 26 letters', 'all a', 'random ab', 'periodic', 'almost periodic']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 200000
if kind == 'random 26 letters':
    S = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(N))
elif kind == 'all a':
    S = 'a' * N
elif kind == 'random ab':
    S = ''.join(random.choice('ab') for _ in range(N))
elif kind == 'periodic':
    S = ('aab' * N)[:N]
else:
    S = 'a' * (N - 1) + 'b'
print(N)
print(S)
print(f'N={N}, {kind}', file=sys.stderr)
