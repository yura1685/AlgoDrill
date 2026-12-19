import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, K=20', 'few values, K=20', 'all same, K=20', 'random, K=1', 'distinct, K=10']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 10000
K = int(kind.split('K=')[1])
if kind.startswith('random'):
    A = [random.randint(1, N) for _ in range(N)]
elif kind.startswith('few'):
    A = [random.randint(1, 5) for _ in range(N)]
elif kind.startswith('all same'):
    A = [1] * N
else:
    A = random.sample(range(1, N + 1), N)
print(N, K)
print(*A)
print(f'N={N}, {kind}', file=sys.stderr)
