import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'short jobs', 'many ties', 'all disjoint', 'all the same']
kind = CASES[seed % len(CASES)]
N = 200000
T = 10**9
jobs = []
for i in range(N):
    if kind == 'random':
        s, t = sorted(random.sample(range(T + 1), 2))
        w = random.randint(1, 10**9)
    elif kind == 'short jobs':
        s = random.randint(0, T - 20000)
        t = s + random.randint(1, 20000)
        w = random.randint(1, 10**9)
    elif kind == 'many ties':
        s = random.randint(0, N // 2)
        t = s + random.randint(1, 3)
        w = t - s
    elif kind == 'all disjoint':
        s, t = i * 5000, (i + 1) * 5000
        w = 10**9
    else:
        s, t, w = 0, T, 10**9
    jobs.append((s, t, w))
random.shuffle(jobs)
print(N)
print('\n'.join(f'{s} {t} {w}' for s, t, w in jobs))
print(f'N={N}, {kind}', file=sys.stderr)
