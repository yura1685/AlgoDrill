import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['full rank', 'rank 20', 'all zero']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 60
Q = 200000
if kind == 'full rank':
    A = [random.randrange(1 << 60) for _ in range(N)]
elif kind == 'rank 20':
    base = [random.randrange(1 << 60) for _ in range(20)]
    A = []
    for _ in range(N):
        x = 0
        for b in base:
            if random.random() < 0.5:
                x ^= b
        A.append(x)
else:
    A = [0] * N
print(N, Q)
print(*A)
print('\n'.join(str(random.randint(1, 1 << N)) for _ in range(Q)))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
