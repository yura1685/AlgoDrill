import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all c=1', 'all c=2', 'disconnected']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M = 70, 3000
out = [f'{N} {M}']
for _ in range(M):
    if kind == 'disconnected':  # 頂点 70 には辺がない
        u, v = random.sample(range(1, N), 2)
    else:
        u, v = random.sample(range(1, N + 1), 2)
    c = {'all c=1': 1, 'all c=2': 2}.get(kind) or random.randint(1, 2)
    out.append(f'{u} {v} {c}')
print('\n'.join(out))
print(f'N={N}, M={M}, {kind}', file=sys.stderr)
