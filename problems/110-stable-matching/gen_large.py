import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all students have the same preference', 'cyclic (many stable matchings)', 'all labs prefer later students', 'similar preferences']
kind = CASES[seed % len(CASES)]
N = 1000


def noisy():
    return sorted(range(1, N + 1), key=lambda x: x + random.random() * 50)


def shuffled():
    p = list(range(1, N + 1))
    random.shuffle(p)
    return p


if kind == 'random':
    P = [shuffled() for _ in range(N)]
    R = [shuffled() for _ in range(N)]
elif kind == 'all students have the same preference':
    P = [shuffled()] * N
    R = [shuffled() for _ in range(N)]
elif kind == 'cyclic (many stable matchings)':
    base, base2 = shuffled(), shuffled()
    P, R = [None] * N, [None] * N
    for i in range(N):
        P[base[i] - 1] = base2[i:] + base2[:i]
        R[base2[i] - 1] = base[i + 1:] + base[:i + 1]
elif kind == 'all labs prefer later students':
    P = [list(range(1, N + 1)) for _ in range(N)]
    R = [list(range(N, 0, -1)) for _ in range(N)]
else:
    P = [noisy() for _ in range(N)]
    R = [noisy() for _ in range(N)]
print(N)
for p in P + R:
    print(*p)
print(f'N={N}, {kind}', file=sys.stderr)
