from bisect import bisect_left

N, Q = map(int, input().split())
A = list(map(int, input().split()))
V = sorted(set(A))
idx = {v: i for i, v in enumerate(V)}
cur = [idx[a] for a in A]
B = max(1, len(V).bit_length())

# ウェーブレット行列: 上位ビットの段から、各段の「0 の個数の累積和」と 0 の総数
Zs = []
zeros = []
for lv in range(B - 1, -1, -1):
    z = [0] * (N + 1)
    c = 0
    for i, v in enumerate(cur):
        if not v >> lv & 1:
            c += 1
        z[i + 1] = c
    Zs.append(z)
    zeros.append(c)
    cur = [v for v in cur if not v >> lv & 1] + [v for v in cur if v >> lv & 1]


def less(l, r, x):
    # 半開区間 [l, r) で、圧縮後の値が x 未満の個数
    if x >= 1 << B:
        return r - l
    res = 0
    for k in range(B):
        z = Zs[k]
        l0, r0 = z[l], z[r]
        if x >> (B - 1 - k) & 1:
            res += r0 - l0
            nz = zeros[k]
            l, r = nz + l - l0, nz + r - r0
        else:
            l, r = l0, r0
    return res


out = []
last = 0
for _ in range(Q):
    l, r, a, b = (int(t) ^ last for t in input().split())
    # 値 a 以上 b 以下 = 圧縮後の値が [bisect_left(V, a), bisect_left(V, b + 1)) の範囲
    last = less(l - 1, r, bisect_left(V, b + 1)) - less(l - 1, r, bisect_left(V, a))
    out.append(last)
print('\n'.join(map(str, out)))
