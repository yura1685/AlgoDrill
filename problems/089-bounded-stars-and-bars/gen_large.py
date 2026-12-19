import sys

seed = int(sys.argv[1])
CASES = [(200000, 10**6, 0, 10), (200000, 10**6, 0, 10**9), (200000, 10**6, 3, 7), (1, 10**6, 0, 10**9),
         (200000, 10**6, 5, 5), (200000, 0, 0, 0)]
if seed >= len(CASES):
    sys.exit()
N, S, L, R = CASES[seed]
print(N, S, L, R)
print(f'N={N}, S={S}, L={L}, R={R}', file=sys.stderr)
