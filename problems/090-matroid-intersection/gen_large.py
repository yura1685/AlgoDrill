import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random colors', 'all colors distinct', 'few colors', 'all same color', 'dense on 20 towns']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M = 100, 500
out = [f'{N} {M}']
for j in range(M):
    if kind == 'dense on 20 towns':
        a = random.randint(1, 19)
        b = random.randint(a + 1, 20)
    else:
        a = random.randint(1, N - 1)
        b = random.randint(a + 1, N)
    c = {'random colors': random.randint(1, M), 'all colors distinct': j + 1, 'few colors': random.randint(1, 5),
         'all same color': 1, 'dense on 20 towns': random.randint(1, 30)}[kind]
    out.append(f'{a} {b} {c}')
print('\n'.join(out))
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
