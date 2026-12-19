import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(10**18, 500000), (10**18 - 1, 499999), (2, 500000), (10**18, 1), (999999999999999989, 498960)]
if seed >= 10:
    sys.exit()
if seed < len(CASES):
    N, M = CASES[seed]
else:  # 残りはランダム
    N, M = random.randint(2, 10**18), random.randint(400000, 500000)
print(N, M)
print(f'N={N}, M={M}', file=sys.stderr)
