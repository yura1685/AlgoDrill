import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all 1', 'all 3000']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = M = 3000
A = {'random': lambda: random.randint(1, 3000), 'small values': lambda: random.randint(1, 10),
     'all 1': lambda: 1, 'all 3000': lambda: 3000}[kind]
print(N, M)
print(*[A() for _ in range(N)])
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
