import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random tree', 'path', 'star', 'long path with branches', 'binary tree', 'two long paths', 'caterpillar']
kind = CASES[seed % len(CASES)]
N = 200000
par = [0] * N
for v in range(1, N):
    if kind == 'random tree':
        par[v] = random.randrange(v)
    elif kind == 'path':
        par[v] = v - 1
    elif kind == 'star':
        par[v] = 0
    elif kind == 'long path with branches':
        par[v] = random.randint(max(0, v - 5), v - 1)
    elif kind == 'binary tree':
        par[v] = (v - 1) // 2
    elif kind == 'two long paths':
        par[v] = max(0, v - 2)
    else:
        par[v] = v - 1 if v < N // 2 else v - N // 2
name = [1] + random.sample(range(2, N + 1), N - 1)
p = [0] * (N + 1)
for v in range(1, N):
    p[name[v]] = name[par[v]]
X = 1 if seed % 3 == 1 else 10**9
print(N)
print(*p[2:])
print(*[random.randint(1, X) for _ in range(N)])
print(f'N={N}, w<={X}, {kind}', file=sys.stderr)
