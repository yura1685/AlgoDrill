import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree', 'path', 'star', 'caterpillar', 'binary tree']
if seed >= 10:
    sys.exit()
shape = CASES[seed % len(CASES)]
N = 200000
lab = list(range(1, N + 1))
random.shuffle(lab)
out = [str(N)]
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
    out.append(f'{lab[p - 1]} {lab[v - 1]} {random.randint(1, 10**9)}')
print('\n'.join(out))
print(f'N={N}, {shape}', file=sys.stderr)
