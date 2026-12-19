import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'path-like', 'small weights', 'no edges']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, M, Q = 100000, 200000, 100000
W = 10 if kind == 'small weights' else 10**9
if kind == 'no edges':
    M = 0
X = [random.randint(1, 10**9) for _ in range(N)]
E = []
for _ in range(M):
    if kind == 'path-like':
        u = random.randint(1, N - 1)
        E.append((u, u + 1, random.randint(1, W)))
    else:
        E.append((random.randint(1, N), random.randint(1, N), random.randint(1, W)))
# 聞きたい (v, lim) を先に決め、答えをオフライン（lim の小さい順に Union-Find）で求めてからエンコードする
qs = [(random.randrange(N), random.randint(1, min(W + 1, 10**9))) for _ in range(Q)]
par = list(range(N))
tot = X[:]


def find(x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


ans = [0] * Q
es = sorted(E, key=lambda e: e[2])
i = 0
for k in sorted(range(Q), key=lambda k: qs[k][1]):
    v, lim = qs[k]
    while i < M and es[i][2] <= lim:
        a, b = find(es[i][0] - 1), find(es[i][1] - 1)
        if a != b:
            par[a] = b
            tot[b] += tot[a]
        i += 1
    ans[k] = tot[find(v)]
out = [f'{N} {M} {Q}', ' '.join(map(str, X))]
out += [f'{u} {v} {w}' for u, v, w in E]
last = 0
for k in range(Q):
    v, lim = qs[k]
    out.append(f'{(v - last) % N} {(lim - 1 - last) % 10**9}')
    last = ans[k]
print('\n'.join(out))
print(f'N={N}, M={M}, Q={Q}, {kind}', file=sys.stderr)
