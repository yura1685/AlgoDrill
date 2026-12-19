import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
MOD = 998244353
CASES = ['random', 'N=10^18', 'c all MOD-1', 'N=1', 'a all zero']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
K = 200
N = {'N=10^18': 10**18, 'N=1': 1}.get(kind) or random.randint(1, 10**18)
a = [0] * K if kind == 'a all zero' else [random.randrange(MOD) for _ in range(K)]
c = [MOD - 1] * K if kind == 'c all MOD-1' else [random.randrange(MOD) for _ in range(K)]
print(K, N)
print(*a)
print(*c)
print(f'K={K}, N={N}' + ('' if kind.startswith('N=') or kind == 'random' else f', {kind}'), file=sys.stderr)
