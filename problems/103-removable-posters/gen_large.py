import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'tiny posters', 'whole board', 'thin rows and columns', 'medium posters']
kind = CASES[seed % len(CASES)]
H = W = 1500
N = 200000


def interval(n, length):
    k = random.randint(1, min(n, length))
    l = random.randint(1, n - k + 1)
    return l, l + k - 1


out = [f'{H} {W} {N}']
for i in range(N):
    if kind == 'random':
        a, b = sorted(random.randint(1, H) for _ in range(2))
        c, d = sorted(random.randint(1, W) for _ in range(2))
    elif kind == 'tiny posters':
        (a, b), (c, d) = interval(H, 4), interval(W, 4)
    elif kind == 'whole board':
        a, b, c, d = (1, H, 1, W) if i == 0 else (random.randint(1, 3), 3, random.randint(1, 3), 3)
    elif kind == 'thin rows and columns':
        if i % 2:
            (a, b), (c, d) = interval(H, 1), interval(W, 30)
        else:
            (a, b), (c, d) = interval(H, 30), interval(W, 1)
    else:
        (a, b), (c, d) = interval(H, 10), interval(W, 10)
    out.append(f'{a} {b} {c} {d}')
print('\n'.join(out))
print(f'H=W={H}, N={N}, {kind}', file=sys.stderr)
