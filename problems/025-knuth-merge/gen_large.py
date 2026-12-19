import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all equal', 'increasing', 'small values']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 2000
if kind == 'random':
    A = [random.randint(1, 10**9) for _ in range(N)]
elif kind == 'all equal':
    A = [10**9] * N
elif kind == 'increasing':
    A = [i * 400000 + 1 for i in range(N)]
else:
    A = [random.randint(1, 5) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
