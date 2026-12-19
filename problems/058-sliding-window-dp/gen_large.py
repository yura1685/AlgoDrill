import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'K=1', 'K=N', 'small C', 'increasing C']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
X = 10**9
K = {'K=1': 1, 'K=N': N}.get(kind) or random.randint(1, 1000)
if kind == 'small C':
    C = [random.randint(1, 5) for _ in range(N)]
elif kind == 'increasing C':
    C = [i * 5000 + 1 for i in range(N)]
else:
    C = [random.randint(1, X) for _ in range(N)]
print(N, K)
print(*C)
print(f'N={N}, K={K}' + ('' if kind.startswith('K=') else f', {kind}'), file=sys.stderr)
