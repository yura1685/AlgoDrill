import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'short intervals', 'chain', 'nested']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 100000
X = 10**9
out = [f'{N} {Q}']
for i in range(N):
    if kind == 'random':
        l = random.randint(1, X - 1)
        r = random.randint(l + 1, X)
    elif kind == 'short intervals':
        l = random.randint(1, X - 100)
        r = l + random.randint(1, 100)
    elif kind == 'chain':  # 少しずつ重なる区間が一列に並ぶ（たくさん乗り継ぐ）
        l = i * 9990 + 1
        r = l + 9990 + random.randint(0, 5)
    else:
        l = random.randint(1, X // 2 - 1)
        r = X - l
    out.append(f'{l} {r}')
for _ in range(Q):
    if kind == 'chain':
        L = random.randint(1, N * 4995)
        R = random.randint(L + 1, N * 9990)
    else:
        L = random.randint(1, X - 1)
        R = random.randint(L + 1, X)
    out.append(f'{L} {R}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
