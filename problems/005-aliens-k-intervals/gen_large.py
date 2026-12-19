import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'K=1', 'K=N', 'alternating', 'small values']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
X = 10**9
K = {'K=1': 1, 'K=N': N, 'alternating': N // 2}.get(kind, random.randint(1, N))
if kind == 'alternating':
    A = [random.randint(1, X) * (1 if i % 2 else -1) for i in range(N)]
elif kind == 'small values':
    A = [random.randint(-2, 2) for _ in range(N)]
else:
    A = [random.randint(-X, X) for _ in range(N)]
print(N, K)
print(*A)
print(f'N={N}, K={K}' + ('' if kind.startswith('K=') else f', {kind}'), file=sys.stderr)
