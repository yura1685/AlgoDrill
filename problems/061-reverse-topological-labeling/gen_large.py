import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random DAG', 'long chain', 'star', 'with a cycle', 'few edges']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 200000
order = list(range(1, N + 1))
random.shuffle(order)
pos = {v: i for i, v in enumerate(order)}
E = []
if kind == 'long chain':
    E = [(order[i], order[i + 1]) for i in range(N - 1)] + [(order[0], order[-1])]
elif kind == 'star':
    E = [(order[0], order[i]) for i in range(1, N)] + [(order[1], order[2])]
elif kind == 'few edges':
    M = 1000
if not E:
    while len(E) < M:
        a, b = random.sample(range(1, N + 1), 2)
        if pos[a] > pos[b]:
            a, b = b, a
        E.append((a, b))
    if kind == 'with a cycle':
        E[-1] = (order[-1], order[0])
        E[-2] = (order[0], order[N // 2])
        E[-3] = (order[N // 2], order[-1])
random.shuffle(E)
print(N, len(E))
print('\n'.join(f'{a} {b}' for a, b in E))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
