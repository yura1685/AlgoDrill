import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, C random', 'random, C=0', 'random, C=10^12', 'all positive', 'alternating']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
X = 10**4
if kind == 'all positive':
    A = [random.randint(1, X) for _ in range(N)]
elif kind == 'alternating':
    A = [X if i % 2 else -X for i in range(N)]
else:
    A = [random.randint(-X, X) for _ in range(N)]
C = {'random, C=0': 0, 'random, C=10^12': 10**12}.get(kind, random.randint(0, 10**12))
print(N, C)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
