import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree', 'path', 'star', 'binary tree', 'caterpillar']
if seed >= 10:
    sys.exit()
shape = CASES[seed % len(CASES)]
N = Q = 100000
lab = list(range(1, N + 1))
random.shuffle(lab)
out = [f'{N} {Q}']
for v in range(2, N + 1):
    if shape == 'random tree':
        p = random.randint(1, v - 1)
    elif shape == 'path':
        p = v - 1
    elif shape == 'star':
        p = 1
    elif shape == 'binary tree':
        p = v // 2
    else:
        p = v - 1 if v <= N // 2 else random.randint(1, N // 2)
    out.append(f'{lab[p - 1]} {lab[v - 1]}')
for _ in range(Q):
    out.append(f'{random.randint(1, N)} {random.randint(1, N)}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {shape}', file=sys.stderr)
