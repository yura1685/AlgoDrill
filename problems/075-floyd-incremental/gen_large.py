import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['complete graph', 'path only', 'small weights', 'useless updates']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, Q = 200, 200
X = 5 if kind == 'small weights' else 10**9
if kind == 'path only':
    E = [(v, v + 1, random.randint(1, X)) for v in range(1, N)]
else:
    E = [(u, v, random.randint(1, X)) for u in range(1, N + 1) for v in range(u + 1, N + 1)]
random.shuffle(E)
out = [f'{N} {len(E)} {Q}'] + [f'{u} {v} {w}' for u, v, w in E]
for _ in range(Q):
    a, b = random.sample(range(1, N + 1), 2)
    c = 10**9 if kind == 'useless updates' else random.randint(1, X)
    out.append(f'{a} {b} {c}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, Q={Q}, {kind}', file=sys.stderr)
