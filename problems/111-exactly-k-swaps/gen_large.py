import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(5000, 5000), (5000, 4999), (2, 5000), (2, 4999), (100, 4950), (100, 4949), (5000, 0)]
if seed < len(CASES):
    N, K = CASES[seed]
else:  # 残りはランダム
    N, K = random.randint(4000, 5000), random.randint(4000, 5000)
print(N, K)
print(f'N={N}, K={K}', file=sys.stderr)
