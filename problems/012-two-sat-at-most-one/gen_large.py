import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [('D=200000', 200000), ('D=N', 100000), ('D=1000', 1000), ('D=2', 2)]
if seed >= 10:
    sys.exit()
kind, D = CASES[seed % len(CASES)]
N, M = 100000, 100000
out = [f'{N} {D} {M}']
for _ in range(N):
    a, b = random.sample(range(1, D + 1), 2)
    out.append(f'{a} {b}')
for _ in range(M):
    x, y = random.sample(range(1, N + 1), 2)
    out.append(f'{x} {random.randint(1, 2)} {y} {random.randint(1, 2)}')
print('\n'.join(out))
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
