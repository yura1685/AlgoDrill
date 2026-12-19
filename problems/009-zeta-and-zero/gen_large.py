import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'few bits', 'all zero', 'all 2^20-1']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 200000
if kind == 'random':
    A = [random.randrange(1 << 20) for _ in range(N)]
elif kind == 'few bits':
    A = [random.randrange(1 << 20) & random.randrange(1 << 20) & random.randrange(1 << 20) for _ in range(N)]
elif kind == 'all zero':
    A = [0] * N
else:
    A = [(1 << 20) - 1] * N
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
