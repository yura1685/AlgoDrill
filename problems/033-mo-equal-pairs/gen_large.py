import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all same', 'distinct', 'few values, long ranges', 'short ranges']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 50000
if kind == 'random':
    A = [random.randint(1, N) for _ in range(N)]
elif kind == 'all same':
    A = [1] * N
elif kind == 'distinct':
    A = random.sample(range(1, N + 1), N)
else:
    A = [random.randint(1, 30) for _ in range(N)]
out = [f'{N} {Q}', ' '.join(map(str, A))]
for _ in range(Q):
    if kind == 'few values, long ranges':
        l = random.randint(1, N // 10)
        r = random.randint(N - N // 10, N)
    elif kind == 'short ranges':
        l = random.randint(1, N)
        r = min(N, l + random.randint(0, 50))
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
    out.append(f'{l} {r}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
