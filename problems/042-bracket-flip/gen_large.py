import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'balanced string', 'all (', 'long ranges']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 50000
if kind == 'balanced string':
    S = '()' * (N // 2)
elif kind == 'all (':
    S = '(' * N
else:
    S = ''.join(random.choice('()') for _ in range(N))
out = [f'{N} {Q}', S]
for j in range(Q):
    if kind == 'long ranges':
        l = random.randint(1, 100)
        r = random.randint(N - 100, N)
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
    t = 2 if j == Q - 1 else random.randint(1, 2)
    out.append(f'{t} {l} {r}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
