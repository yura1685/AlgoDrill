import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random 50%', 'all 1', 'sparse', 'K=1']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 80
K = 1 if kind == 'K=1' else random.choice([10**18, random.randint(1, 10**18)])
p = {'random 50%': 0.5, 'all 1': 1, 'sparse': 0.03, 'K=1': 0.5}[kind]
print(N, K)
for _ in range(N):
    print(*[1 if random.random() < p else 0 for _ in range(N)])
print(f'N={N}, K={K}' + ('' if kind == 'K=1' else f', {kind}'), file=sys.stderr)
