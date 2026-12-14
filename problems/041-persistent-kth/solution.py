N, Q = map(int, input().split())
A = list(map(int, input().split()))
V = sorted(set(A))
K = len(V)
idx = {v: i for i, v in enumerate(V)}

# ノード 0 は空の木（左右の子が自分自身、個数 0）。ノード数は高々 1 + N (⌈log K⌉ + 1)
SZ = 1 + N * (K.bit_length() + 1)
Lc = [0] * SZ
Rc = [0] * SZ
C = [0] * SZ
roots = [0] * (N + 1)
node = 1
for i, a in enumerate(A):
    p = idx[a]
    prev = roots[i]
    roots[i + 1] = node
    lo, hi = 0, K
    # 根から葉まで新しいノードを作り、道から外れる側は前の版を共有する
    while True:
        C[node] = C[prev] + 1
        if hi - lo == 1:
            node += 1
            break
        mid = (lo + hi) // 2
        if p < mid:
            Rc[node] = Rc[prev]
            Lc[node] = node + 1
            prev = Lc[prev]
            hi = mid
        else:
            Lc[node] = Lc[prev]
            Rc[node] = node + 1
            prev = Rc[prev]
            lo = mid
        node += 1

out = []
for _ in range(Q):
    l, r, k = map(int, input().split())
    a, b = roots[l - 1], roots[r]
    lo, hi = 0, K
    while hi - lo > 1:
        mid = (lo + hi) // 2
        c = C[Lc[b]] - C[Lc[a]]
        if k <= c:
            a, b = Lc[a], Lc[b]
            hi = mid
        else:
            k -= c
            a, b = Rc[a], Rc[b]
            lo = mid
    out.append(V[lo])
print('\n'.join(map(str, out)))
