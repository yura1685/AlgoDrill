import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'never reached', 'reached early', 'one owner']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = K = 30000
O = [1] * M if kind == 'one owner' else [random.randint(1, N) for _ in range(M)]
if kind == 'never reached':
    P = [10**18] * N
elif kind == 'reached early':
    P = [random.randint(1, 10**9) for _ in range(N)]
else:
    P = [random.randint(1, 10**14) for _ in range(N)]
out = [f'{N} {M} {K}', ' '.join(map(str, O)), ' '.join(map(str, P))]
for _ in range(K):
    l = random.randint(1, M)
    out.append(f'{l} {random.randint(l, M)} {random.randint(1, 10**9)}')
print('\n'.join(out))
print(f'N={N}, M={M}, K={K}, {kind}', file=sys.stderr)
