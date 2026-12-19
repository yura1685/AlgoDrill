import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all max', 'small M', 'Fibonacci-like']
EXTRA = [0, 2, 3]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
T = 100000
X = 10**9
out = [str(T)]
for _ in range(T):
    if kind == 'random':
        n, m, a, b = random.randint(1, X), random.randint(1, X), random.randint(0, X), random.randint(0, X)
    elif kind == 'all max':
        n, m, a, b = X, X, X, X
    elif kind == 'small M':
        n, m, a, b = random.randint(1, X), random.randint(1, 10), random.randint(0, X), random.randint(0, X)
    else:  # ユークリッドの互除法の回数が多くなる組
        n, m, a, b = X, 701408733, 433494437, random.randint(0, X)
    out.append(f'{n} {m} {a} {b}')
print('\n'.join(out))
print(f'T={T}, {kind}', file=sys.stderr)
