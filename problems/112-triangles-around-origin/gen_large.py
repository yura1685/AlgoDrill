import random
import sys
from math import gcd

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'many opposite pairs', 'one half plane', 'almost the same directions', 'two narrow bundles']
kind = CASES[seed % len(CASES)]
N = 200000
X = 10**9
pts = {}


def add(x, y):
    if (x or y) and len(pts) < N:
        g = gcd(x, y)
        if (x // g, y // g) not in pts:
            pts[x // g, y // g] = (x, y)


if kind == 'many opposite pairs':
    for x in range(-300, 301):
        for y in range(-300, 301):
            if gcd(x, y) == 1:
                k = random.randint(1, 10**6)
                add(x * k, y * k)
while len(pts) < N:
    if kind == 'one half plane':
        add(random.randint(-X, X), random.randint(0, X))
    elif kind == 'almost the same directions':
        s = random.choice([1, -1])
        add(s * (X - random.randint(0, 1000)), s * (X - random.randint(0, 1000)))
    elif kind == 'two narrow bundles':
        if random.random() < 0.5:
            add(X - random.randint(0, 10**5), random.randint(-1000, 1000))
        else:
            add(-X + random.randint(0, 10**5), random.randint(-1000, 1000))
    else:
        add(random.randint(-X, X), random.randint(-X, X))
pts = list(pts.values())
random.shuffle(pts)
print(N)
print('\n'.join(f'{x} {y}' for x, y in pts))
print(f'N={N}, {kind}', file=sys.stderr)
