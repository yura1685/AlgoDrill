import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'whole range, slowly decreasing', 'short ranges, slowly decreasing', 'sorted, long ranges', 'chmin and sum alternately']
kind = CASES[seed % len(CASES)]
N = Q = 100000
X = 10**9
A = [random.randint(X // 2, X) for _ in range(N)]
if kind == 'sorted, long ranges':
    A.sort()
out = [f'{N} {Q}', ' '.join(map(str, A))]
for j in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    x = X - (X // 2) * j // Q
    t = random.choice([1, 2, 3])
    if kind == 'random':
        x = random.randint(0, X) if random.random() < 0.01 else random.randint(X * 9 // 10, X)
    elif kind == 'whole range, slowly decreasing':
        l, r = random.randint(1, 10), random.randint(N - 10, N)
    elif kind == 'short ranges, slowly decreasing':
        r = min(N, l + random.randint(0, 100))
        t = random.choice([1, 1, 1, 2, 3])
    elif kind == 'sorted, long ranges':
        l, r = random.randint(1, N // 2), random.randint(N // 2, N)
        x += random.randint(-10**6, 10**6)
    else:
        t = 1 if j % 2 == 0 else 2
    if j == Q - 1:
        t = 2
    if t == 1:
        out.append(f'1 {l} {r} {max(0, min(X, x))}')
    else:
        out.append(f'{t} {l} {r}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
