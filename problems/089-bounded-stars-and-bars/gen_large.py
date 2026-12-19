import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(200000, 10**6, 0, 10), (200000, 10**6, 0, 10**9), (200000, 10**6, 3, 7), (1, 10**6, 0, 10**9),
         (200000, 10**6, 5, 5), (200000, 0, 0, 0)]
if seed >= 10:
    sys.exit()
if seed < len(CASES):
    N, S, L, R = CASES[seed]
else:  # 残りはランダム
    N, S = random.randint(100000, 200000), random.randint(500000, 10**6)
    L = random.randint(0, 3)
    R = random.randint(L, L + 20)
print(N, S, L, R)
print(f'N={N}, S={S}, L={L}, R={R}', file=sys.stderr)
