import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'W small', 'W huge', 'equal weights', 'small values']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 36
X = 10**15
if kind == 'equal weights':
    items = [(random.randint(1, X), 10**13) for _ in range(N)]
elif kind == 'small values':
    items = [(random.randint(1, 10), random.randint(1, 10)) for _ in range(N)]
else:
    items = [(random.randint(1, X), random.randint(1, X)) for _ in range(N)]
tot = sum(w for _, w in items)
if kind == 'W small':
    W = min(w for _, w in items) + 1
elif kind == 'W huge':
    W = 10**18
else:
    W = random.randint(tot // 3, tot * 2 // 3)
print(N, W)
print('\n'.join(f'{v} {w}' for v, w in items))
print(f'N={N}, {kind}', file=sys.stderr)
