import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random, C random', 'C=0', 'C=10^12', 'consecutive X', 'X with big gaps']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 200000
if kind == 'consecutive X':
    X = list(range(500000, 500000 + N))
elif kind == 'X with big gaps':
    X = [i * 5 for i in range(N)]
else:
    X = sorted(random.sample(range(10**6 + 1), N))
C = {'C=0': 0, 'C=10^12': 10**12}.get(kind)
if C is None:
    C = random.randint(0, 10**12)
print(N, C)
print(*X)
print(f'N={N}, C={C}' + ('' if kind.startswith('C=') or kind.startswith('random') else f', {kind}'), file=sys.stderr)
