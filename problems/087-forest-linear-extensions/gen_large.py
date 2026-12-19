import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random forest', 'one long chain', 'star', 'all roots', 'binary tree']
EXTRA = [0, 1, 2, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
perm = list(range(1, N + 1))
random.shuffle(perm)
p = [0] * N
for k in range(1, N):
    if kind == 'random forest':
        if random.random() < 0.99:
            p[perm[k] - 1] = perm[random.randint(0, k - 1)]
    elif kind == 'one long chain':
        p[perm[k] - 1] = perm[k - 1]
    elif kind == 'star':
        p[perm[k] - 1] = perm[0]
    elif kind == 'binary tree':
        p[perm[k] - 1] = perm[(k - 1) // 2]
print(N)
print(*p)
print(f'N={N}, {kind}', file=sys.stderr)
