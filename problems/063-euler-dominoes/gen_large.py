import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random walk, many values', 'random walk, few values', 'random', 'all same domino', 'cycle']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
X = 200000
if kind.startswith('random walk'):
    V = X if 'many' in kind else 5
    v = random.randint(1, V)
    D = []
    for _ in range(N):
        w = random.randint(1, V)
        D.append((v, w))
        v = w
elif kind == 'random':
    D = [(random.randint(1, X), random.randint(1, X)) for _ in range(N)]
elif kind == 'all same domino':
    D = [(7, 7)] * N
else:
    D = [(i + 1, (i + 1) % N + 1) for i in range(N)]
random.shuffle(D)
D = [(b, a) if random.random() < 0.5 else (a, b) for a, b in D]
print(N)
print('\n'.join(f'{a} {b}' for a, b in D))
print(f'N={N}, {kind}', file=sys.stderr)
