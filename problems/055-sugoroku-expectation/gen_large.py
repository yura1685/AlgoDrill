import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'M=1', 'M=N', 'K=0', 'K=N-1, M=2']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 200000
M = {'M=1': 1, 'M=N': N, 'K=N-1, M=2': 2}.get(kind) or random.randint(1, 1000)
if kind == 'K=0':
    X = []
elif kind == 'K=N-1, M=2':
    X = list(range(1, N))
else:
    X = sorted(x for x in range(1, N) if random.random() < 0.35)
print(N, M, len(X))
print(*X)
print(f'N={N}, M={M}, K={len(X)}' + (f', {kind}' if kind == 'random' else ''), file=sys.stderr)
