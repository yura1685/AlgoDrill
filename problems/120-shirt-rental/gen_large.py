import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'D=0', 'large D', 'narrow range', 'huge crowd in a few sizes']
kind = CASES[seed % len(CASES)]
N = Q = 200000
X = 10**9
if kind == 'random':
    K, D, lo, hi = 10**8, random.randint(100, 1000), 1, None
elif kind == 'D=0':
    K, D, lo, hi = 10**9, 0, 1, None
elif kind == 'large D':
    K, D, lo, hi = 10**8, 100000, 1, None
elif kind == 'narrow range':
    K, D, lo, hi = 10**7, 1000, 1000, 1300
else:
    K, D, lo, hi = 10**9, 100, N // 2, N // 2 + 10
if hi is None:
    hi = N - D
c = [0] * (N + 1)
present = []             # 会場に 1 人以上いるサイズ
where = [-1] * (N + 1)   # present の中での位置
total = 0                # 全体の人数
over = set()             # K 人を超えているサイズ
cap = K * (hi - lo + 1 + D)
fill = True
out = [f'{N} {Q} {K} {D}']
for j in range(Q):
    # 人数が上限の前後を行き来するようにして、Yes と No の両方が出るようにする
    if kind == 'D=0':
        fill = not over or random.random() < 0.3
    elif total > cap * 1.05:
        fill = False
    elif total < cap * 0.8:
        fill = True
    if not present or random.random() < (0.9 if fill else 0.1):
        s = random.randint(lo, hi)
        x = random.randint(1, X)
        if kind == 'D=0' and random.random() < 0.9 and c[s] < K:
            x = random.randint(1, K - c[s])
    else:
        s = random.choice(present)
        if kind == 'D=0' and over:
            s = min(over)
        x = -random.randint((c[s] + 1) // 2, c[s])
        x = max(x, -X)
    c[s] += x
    if c[s] > K:
        over.add(s)
    else:
        over.discard(s)
    total += x
    if c[s] and where[s] == -1:
        where[s] = len(present)
        present.append(s)
    elif not c[s]:
        t = present.pop()
        if t != s:
            present[where[s]] = t
            where[t] = where[s]
        where[s] = -1
    out.append(f'{s} {x}')
print('\n'.join(out))
print(f'N={N}, Q={Q}, K={K}, D={D}, {kind}', file=sys.stderr)
