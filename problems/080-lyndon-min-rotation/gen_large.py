import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random 26 letters', 'all a', 'random ab', 'periodic', 'one b among a']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 500000
if kind == 'random 26 letters':
    S = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(N))
elif kind == 'all a':
    S = 'a' * N
elif kind == 'random ab':
    S = ''.join(random.choice('ab') for _ in range(N))
elif kind == 'periodic':
    S = ('abaab' * N)[:N]
else:
    k = random.randrange(N)
    S = 'a' * k + 'b' + 'a' * (N - k - 1)
print(N)
print(S)
print(f'N={N}, {kind}', file=sys.stderr)
