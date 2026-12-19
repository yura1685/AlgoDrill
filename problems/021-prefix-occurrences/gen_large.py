import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all a', 'random ab', 'random 26 letters', 'periodic', 'Fibonacci string']
EXTRA = [1, 2]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
n = m = 200000
if kind == 'all a':
    S, T = 'a' * n, 'a' * m
elif kind == 'random ab':
    S = ''.join(random.choice('ab') for _ in range(n))
    T = ''.join(random.choice('ab') for _ in range(m))
elif kind == 'random 26 letters':
    al = 'abcdefghijklmnopqrstuvwxyz'
    S = ''.join(random.choice(al) for _ in range(n))
    T = ''.join(random.choice(al) for _ in range(m))
elif kind == 'periodic':
    base = 'aab'
    S = (base * n)[:n]
    T = ('ab' + base * m)[:m]
else:
    a, b = 'a', 'ab'
    while len(b) < n:
        a, b = b, b + a
    S, T = b[:n], b[:m]
print(S)
print(T)
print(f'|S|={n}, |T|={m}, {kind}', file=sys.stderr)
