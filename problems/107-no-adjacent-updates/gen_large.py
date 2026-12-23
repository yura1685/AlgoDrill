import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all positive', 'mostly negative', 'maximum values', 'N=1', 'updates at the ends']
EXTRA = [0, 1, 2, 5]  # 7 件目以降は、乱数で中身が変わる種類を繰り返す
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
N = Q = 200000
if kind == 'N=1':
    N = 1


def value():
    if kind == 'all positive':
        return random.randint(1, 10**9)
    if kind == 'mostly negative':
        return random.randint(1, 10**9) if random.random() < 0.1 else -random.randint(1, 10**9)
    if kind == 'maximum values':
        return 10**9
    return random.randint(-10**9, 10**9)


out = [f'{N} {Q}', ' '.join(str(value()) for _ in range(N))]
for _ in range(Q):
    if kind == 'updates at the ends':
        p = random.choice([1, 2, N - 1, N])
    else:
        p = random.randint(1, N)
    out.append(f'{p} {value()}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
