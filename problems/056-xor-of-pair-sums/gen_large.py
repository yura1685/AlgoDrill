import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'small values', 'all max', 'powers of two']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 100000
X = 10**8
if kind == 'random':
    A = [random.randint(0, X) for _ in range(N)]
elif kind == 'all same':
    A = [12345678] * N
elif kind == 'small values':
    A = [random.randint(0, 7) for _ in range(N)]
elif kind == 'all max':
    A = [X] * N
else:
    A = [1 << random.randint(0, 26) for _ in range(N)]
print(N)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
