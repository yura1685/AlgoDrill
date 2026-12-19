import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['x-monotone, big coordinates', 'x-monotone, small coordinates', 'rectangle with collinear points',
         'convex polygon']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = 100000
X = 10**9
if kind.startswith('x-monotone'):
    R = X if 'big' in kind else N
    xs = sorted(random.sample(range(-R, R + 1), N // 2))
    lo, hi = [], []
    for _ in xs:
        a = random.randint(-R, R - 1)
        b = random.randint(a + 1, R)
        lo.append(a)
        hi.append(b)
    P = list(zip(xs, lo)) + list(zip(xs[::-1], hi[::-1]))
elif kind == 'rectangle with collinear points':
    k = N // 4
    step = 2 * X // k
    P = [(-X + i * step, -X) for i in range(k)] + [(X, -X + i * step) for i in range(k)]
    P += [(X - i * step, X) for i in range(k)] + [(-X, X - i * step) for i in range(k)]
else:  # 放物線 y = x^2 の上の点（凸）。x は [-31622, 31622] から選ぶので、頂点は 60000 個
    xs = sorted(random.sample(range(-31622, 31623), 60000))
    P = [(x, x * x) for x in xs]
if random.random() < 0.5:
    P = P[::-1]
s = random.randrange(len(P))
P = P[s:] + P[:s]
print(len(P))
print('\n'.join(f'{x} {y}' for x, y in P))
print(f'N={len(P)}, {kind}', file=sys.stderr)
