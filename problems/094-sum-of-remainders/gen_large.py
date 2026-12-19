import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
X = 10**12
CASES = [(X, X), (X, 1), (1, X), (random.randint(1, X), random.randint(1, X)), (999999999989, X - 1)]
if seed >= len(CASES):
    sys.exit()
N, M = CASES[seed]
print(N, M)
print(f'N={N}, M={M}', file=sys.stderr)
