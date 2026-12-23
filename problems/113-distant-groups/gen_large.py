import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(10**9, 200000, 0), (10**9, 200000, 1), (10**9, 200000, 100000), (200000, 200000, 0), (200001, 200000, 3),
         (10**9, 200000, 200000), (998244353, 200000, 1)]
if seed < len(CASES):
    N, K, D = CASES[seed]
else:  # 残りはランダム
    N, K, D = random.randint(10**8, 10**9), random.randint(150000, 200000), random.randint(0, 1000)
print(N, K, D)
print(f'N={N}, K={K}, D={D}', file=sys.stderr)
