import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'all weights 1', 'ladder', 'long path']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = M = 200000
E = []
if kind in ('random', 'all weights 1'):
    W = 1 if kind == 'all weights 1' else 10**9
    for v in range(2, N + 1):
        E.append((random.randint(max(1, v - 50), v - 1), v, random.randint(1, W)))
    while len(E) < M:
        u, v = random.sample(range(1, N + 1), 2)
        E.append((u, v, random.randint(1, W)))
elif kind == 'ladder':  # 長さの等しい 2 本の道がところどころで合流する
    N = 199800
    k = N // 2
    # 上の段: 1..k, 下の段: k+1..2k（頂点 N は下の段の右端）
    for i in range(1, k):
        E.append((i, i + 1, 2))
        E.append((k + i, k + i + 1, 2))
    for i in range(1, k + 1, 1000):
        E.append((i, k + i, 1))
else:
    for v in range(2, N + 1):
        E.append((v - 1, v, random.randint(1, 10)))
    while len(E) < M:
        u = random.randint(1, N - 2)
        E.append((u, u + 2, random.randint(1, 20)))
random.shuffle(E)
print(N, len(E))
out = []
for u, v, w in E:
    if random.random() < 0.5:
        u, v = v, u
    out.append(f'{u} {v} {w}')
print('\n'.join(out))
print(f'N={N}, M={len(E)}, {kind}', file=sys.stderr)
