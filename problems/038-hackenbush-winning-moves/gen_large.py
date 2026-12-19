import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random forest', 'path', 'star', 'binary tree', 'all roots']
EXTRA = [0]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = 200000
P = [0]
for i in range(2, N + 1):
    if kind == 'random forest':
        P.append(0 if random.random() < 0.01 else random.randint(1, i - 1))
    elif kind == 'path':
        P.append(i - 1)
    elif kind == 'star':
        P.append(1)
    elif kind == 'binary tree':
        P.append(i // 2)
    else:
        P.append(0)
print(N)
print(*P)
print(f'N={N}, {kind}', file=sys.stderr)
