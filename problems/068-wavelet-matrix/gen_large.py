import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'small values', 'all same', 'wide ranges']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N = Q = 50000
X = {'small values': 10, 'all same': 0}.get(kind, 10**9)
A = [random.randint(0, X) for _ in range(N)]
qs = []
for _ in range(Q):
    if kind == 'wide ranges':
        l, r = random.randint(1, 100), random.randint(N - 100, N)
        a, b = random.randint(0, 10**8), random.randint(9 * 10**8, 10**9)
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
        a = random.randint(0, max(X, 1))
        b = random.randint(a, max(X, 1))
    qs.append((l, r, a, b))
# 答え（区間 [l, r] の値のうち [a, b] に入る個数）をオフラインで求める:
# 位置の順に値を BIT に入れ、cnt(r) - cnt(l - 1) を計算する
vals = sorted(set(A))
idx = {v: i + 1 for i, v in enumerate(vals)}
import bisect
bit = [0] * (len(vals) + 1)


def add(i):
    while i <= len(vals):
        bit[i] += 1
        i += i & -i


def pref(i):
    s = 0
    while i > 0:
        s += bit[i]
        i -= i & -i
    return s


ev = []
for k, (l, r, a, b) in enumerate(qs):
    lo, hi = bisect.bisect_left(vals, a), bisect.bisect_right(vals, b)
    ev.append((l - 1, -1, k, lo, hi))
    ev.append((r, 1, k, lo, hi))
ev.sort()
ans = [0] * Q
pos = 0
for p, sgn, k, lo, hi in ev:
    while pos < p:
        add(idx[A[pos]])
        pos += 1
    ans[k] += sgn * (pref(hi) - pref(lo))
out = [f'{N} {Q}', ' '.join(map(str, A))]
last = 0
for k, (l, r, a, b) in enumerate(qs):
    out.append(f'{l ^ last} {r ^ last} {a ^ last} {b ^ last}')
    last = ans[k]
print('\n'.join(out))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
