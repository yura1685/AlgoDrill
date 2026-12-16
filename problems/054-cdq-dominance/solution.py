N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]

# 同じ点をまとめる（重み付き）
cnt = {}
for p in P:
    cnt[p] = cnt.get(p, 0) + 1
U = sorted(cnt)  # (a, b, c) の辞書順
K = len(U)
A = [u[0] for u in U]
B = [u[1] for u in U]
w = [cnt[u] for u in U]
# c を座標圧縮して BIT の添字に
cs = sorted(set(u[2] for u in U))
cid = {v: i + 1 for i, v in enumerate(cs)}
C = [cid[u[2]] for u in U]
L = len(cs)
bit = [0] * (L + 1)
res = [0] * K


def cdq(lo, hi):
    # U[lo:hi] の中で、左側の点が右側の点に支配される分を数える
    if hi - lo <= 1:
        return
    mid = (lo + hi) // 2
    cdq(lo, mid)
    cdq(mid, hi)
    left = sorted(range(lo, mid), key=B.__getitem__)
    right = sorted(range(mid, hi), key=B.__getitem__)
    k = 0
    nl = len(left)
    for r in right:
        br = B[r]
        while k < nl and B[left[k]] <= br:
            i = C[left[k]]
            x = w[left[k]]
            while i <= L:
                bit[i] += x
                i += i & -i
            k += 1
        i = C[r]
        s = 0
        while i:
            s += bit[i]
            i -= i & -i
        res[r] += s
    for t in range(k):  # BIT を元に戻す
        i = C[left[t]]
        x = w[left[t]]
        while i <= L:
            bit[i] -= x
            i += i & -i


cdq(0, K)
idx = {u: i for i, u in enumerate(U)}
print('\n'.join(str(res[idx[p]] + cnt[p] - 1) for p in P))
