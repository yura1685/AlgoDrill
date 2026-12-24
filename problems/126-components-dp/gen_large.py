import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['N=100, consecutive', 'N=100, small gaps', 'N=60, consecutive', 'N=100, far apart', 'N=80, consecutive']
kind = CASES[seed % len(CASES)]
N, L = 100, random.randint(1990, 2000)
if kind == 'N=60, consecutive':
    N = 60
elif kind == 'N=80, consecutive':
    N = 80
x = random.randint(0, 10**8)
X = []
for i in range(N):
    X.append(x)
    if kind == 'N=100, small gaps':
        x += random.choice([1, 1, 1, 2, 5])
    elif kind == 'N=100, far apart':
        x += random.randint(1, 10**6)
    else:
        x += 1
print(N, L)
print(*X)
print(f'N={N}, L={L}, {kind}', file=sys.stderr)
