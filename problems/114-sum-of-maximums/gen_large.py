import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(10**18, 500000), (10**18, 1), (998244353, 500000), (998244354, 500000), (1, 500000), (300000, 500000)]
if seed < len(CASES):
    N, K = CASES[seed]
else:  # 残りはランダム
    N, K = random.randint(10**17, 10**18), random.randint(400000, 500000)
print(N, K)
print(f'N={N}, K={K}', file=sys.stderr)
