import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all values', 'powers of two', 'odd numbers only', 'half of the values']
kind = CASES[seed % len(CASES)]
X = 1 << 18
K = random.randint(10**18 - 1000, 10**18)
if kind == 'random':
    A = random.sample(range(1, X), 100000)
elif kind == 'all values':
    A = list(range(1, X))
elif kind == 'powers of two':
    A = [1 << i for i in range(18)]
elif kind == 'odd numbers only':
    A = list(range(1, X, 2))
else:
    A = random.sample(range(1, X), X // 2)
random.shuffle(A)
print(K, len(A))
print(*A)
print(f'K={K}, M={len(A)}, {kind}', file=sys.stderr)
