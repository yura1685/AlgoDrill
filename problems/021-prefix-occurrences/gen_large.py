import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all a', 'random ab', 'random 26 letters', 'periodic', 'Fibonacci string']
if seed >= len(CASES):
    sys.exit()
kind = CASES[seed]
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
