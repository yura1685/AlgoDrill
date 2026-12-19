import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random 26 letters', 'all a', 'random ab', 'periodic', 'K too large']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 100000
if kind == 'random 26 letters':
    S = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(N))
elif kind == 'all a':
    S = 'a' * N
elif kind in ('random ab', 'K too large'):
    S = ''.join(random.choice('ab') for _ in range(N))
else:
    S = ('abaab' * N)[:N]
K = 10**10 if kind == 'K too large' else random.randint(1, N * 3000)
print(N, K)
print(S)
print(f'N={N}, K={K}, {kind}', file=sys.stderr)
