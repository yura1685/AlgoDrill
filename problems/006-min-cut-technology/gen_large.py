import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'chain', 'small values']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M, K = 300, 3000, 3000
X = 10 if kind == 'small values' else 10**9


def pair():
    if kind == 'chain':  # 番号の近い頂点どうしをつなぐ
        x = random.randint(1, N - 1)
        y = min(N, x + random.randint(1, 3))
        return (x, y) if random.random() < 0.5 else (y, x)
    return random.sample(range(1, N + 1), 2)


print(N, M, K)
print(*[random.randint(-X, X) for _ in range(N)])
print(*[random.randint(-X, X) for _ in range(N)])
out = []
for _ in range(M):
    x, y = pair()
    out.append(f'{x} {y} {random.randint(1, X)}')
for _ in range(K):
    x, y = pair()
    out.append(f'{x} {y}')
print('\n'.join(out))
print(f'N={N}, M={M}, K={K}, {kind}', file=sys.stderr)
