import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [('random', 'random K'), ('path', 'K=N/2'), ('star', 'K=1'), ('caterpillar', 'random K'),
         ('binary', 'K=N'), ('path', 'K=3')]
if seed >= 10:
    sys.exit()
shape, kk = CASES[seed % len(CASES)]
N = 100000
K = {'K=N/2': N // 2, 'K=1': 1, 'K=N': N, 'K=3': 3}.get(kk) or random.randint(1, N)
lab = list(range(1, N + 1))
random.shuffle(lab)
out = [f'{N} {K}']
for v in range(2, N + 1):
    if shape == 'random':
        p = random.randint(1, v - 1)
    elif shape == 'path':
        p = v - 1
    elif shape == 'star':
        p = 1
    elif shape == 'binary':
        p = v // 2
    else:
        p = random.randint(max(1, v - 2), v - 1)
    out.append(f'{lab[p - 1]} {lab[v - 1]}')
print('\n'.join(out))
print(f'N={N}, K={K}, {shape}', file=sys.stderr)
