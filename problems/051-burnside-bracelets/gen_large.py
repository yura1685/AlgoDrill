import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
# 735134400 は 10^9 以下で約数がとても多い数、999999937 は素数
CASES = [(735134400, 10**9, 'many divisors'), (999999937, 999999999, 'N prime'), (10**9, 10**9, 'max'),
         (1, 10**9, 'N=1'), (536870912, 2, 'N=2^29')]
if seed >= 10:
    sys.exit()
if seed < len(CASES):
    N, K, kind = CASES[seed]
else:
    N, K, kind = random.randint(1, 10**9), random.randint(1, 10**9), 'random'
print(N, K)
print(f'N={N}, K={K}, {kind}', file=sys.stderr)
