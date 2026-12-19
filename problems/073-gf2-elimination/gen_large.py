import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['solvable, k=100', 'random S, k=100', 'few long rows', 'single cells']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 2000
if kind == 'few long rows':
    M = 100
    sw = [sorted(random.sample(range(1, N + 1), random.randint(N // 2, N))) for _ in range(M)]
elif kind == 'single cells':
    sw = [[random.randint(1, N)] for _ in range(M)]
else:
    sw = [sorted(random.sample(range(1, N + 1), 100)) for _ in range(M)]
if kind == 'random S, k=100':
    S = ''.join(random.choice('01') for _ in range(N))
else:
    st = [1] * (N + 1)
    for c in sw:
        if random.random() < 0.5:
            for i in c:
                st[i] ^= 1
    S = ''.join(map(str, st[1:]))
out = [f'{N} {M}', S] + [f'{len(c)} ' + ' '.join(map(str, c)) for c in sw]
print('\n'.join(out))
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
