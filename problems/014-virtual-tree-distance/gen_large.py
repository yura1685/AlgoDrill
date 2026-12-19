import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [('path', 'k=N'), ('random', 'k=2'), ('star', 'random k'),
         ('random', 'random k'), ('binary', 'k=10')]
if seed >= 10:
    sys.exit()
shape, qkind = CASES[seed % len(CASES)]
N = 200000
lab = list(range(1, N + 1))
random.shuffle(lab)
out = [str(N)]
for v in range(2, N + 1):
    p = {'random': random.randint(1, v - 1), 'path': v - 1, 'star': 1, 'binary': v // 2}[shape]
    a, b = lab[p - 1], lab[v - 1]
    if random.random() < 0.5:
        a, b = b, a
    out.append(f'{a} {b} {random.randint(1, 10**9)}')
if qkind == 'k=N':
    ks = [N]
elif qkind == 'k=2':
    ks = [2] * 100000
elif qkind == 'k=10':
    ks = [10] * 20000
else:
    ks = []
    rest = N
    while rest:
        k = min(rest, random.randint(1, 2000))
        ks.append(k)
        rest -= k
out.append(str(len(ks)))
for k in ks:
    out.append(f'{k} ' + ' '.join(map(str, random.sample(range(1, N + 1), k))))
print('\n'.join(out))
print(f'N={N}, Q={len(ks)}, {shape}, {qkind}', file=sys.stderr)
