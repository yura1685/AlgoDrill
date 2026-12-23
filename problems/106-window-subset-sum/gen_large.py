import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small prices', 'all 1', 'all even and S odd', 'mostly even and S odd']
kind = CASES[seed % len(CASES)]
N, S = 200000, 5000
if kind == 'random':
    A = [random.randint(1, 5000) for _ in range(N)]
elif kind == 'small prices':
    A = [random.randint(1, 10) for _ in range(N)]
elif kind == 'all 1':
    A = [1] * N
else:
    S = 4999
    A = [2 * random.randint(1, 2500) for _ in range(N)]
    if kind == 'mostly even and S odd':
        for i in range(N // 40):
            A[random.randrange(N)] = 4999 - 2 * random.randint(0, 5)
print(N, S)
print(*A)
print(f'N={N}, S={S}, {kind}', file=sys.stderr)
