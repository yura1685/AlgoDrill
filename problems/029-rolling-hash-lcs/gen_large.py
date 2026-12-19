import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all a', 'random 26 letters', 'random ab', 'long common part', 'periodic']
EXTRA = [1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
n = m = 200000


def rnd(k, al):
    return ''.join(random.choice(al) for _ in range(k))


if kind == 'all a':
    S, T = 'a' * n, 'a' * m
elif kind == 'random 26 letters':
    al = 'abcdefghijklmnopqrstuvwxyz'
    S, T = rnd(n, al), rnd(m, al)
elif kind == 'random ab':
    S, T = rnd(n, 'ab'), rnd(m, 'ab')
elif kind == 'long common part':
    u = rnd(100000, 'abc')
    S = rnd(30000, 'abc') + u + rnd(70000, 'abc')
    T = rnd(70000, 'abc') + u + rnd(30000, 'abc')
else:
    S = ('abcab' * n)[:n]
    T = ('bcaba' * m)[:m]
print(S)
print(T)
print(f'|S|={len(S)}, |T|={len(T)}, {kind}', file=sys.stderr)
