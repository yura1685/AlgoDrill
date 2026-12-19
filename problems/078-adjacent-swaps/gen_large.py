import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['distinct, shuffled', 'distinct, reversed', 'few values', 'all same', 'impossible']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
N = 200000
if kind.startswith('distinct'):
    A = random.sample(range(1, 10**9 + 1), N)
elif kind == 'all same':
    A = [10**9] * N
else:
    A = [random.randint(1, 3) for _ in range(N)]
B = A[::-1] if kind == 'distinct, reversed' else random.sample(A, N)
if kind == 'impossible':
    B[random.randrange(N)] = 4
print(N)
print(*A)
print(*B)
print(f'N={N}, {kind}', file=sys.stderr)
