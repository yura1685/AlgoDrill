import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all a', 'random ab', 'random 26 letters', 'palindromic blocks', 'Fibonacci string']
EXTRA = [1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
if kind == 'all a':
    S = 'a' * N
elif kind == 'random ab':
    S = ''.join(random.choice('ab') for _ in range(N))
elif kind == 'random 26 letters':
    S = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(N))
elif kind == 'palindromic blocks':
    parts = []
    while sum(map(len, parts)) < N:
        h = ''.join(random.choice('ab') for _ in range(random.randint(1, 1000)))
        parts.append(h + h[::-1])
    S = ''.join(parts)[:N]
else:
    a, b = 'a', 'ab'
    while len(b) < N:
        a, b = b, b + a
    S = b[:N]
print(S)
print(f'N={N}, {kind}', file=sys.stderr)
