import sys

seed = int(sys.argv[1])
CASES = [(10**18, 500000), (10**18 - 1, 499999), (2, 500000), (10**18, 1), (999999999999999989, 498960)]
if seed >= len(CASES):
    sys.exit()
N, M = CASES[seed]
print(N, M)
print(f'N={N}, M={M}', file=sys.stderr)
