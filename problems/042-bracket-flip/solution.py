N, Q = map(int, input().split())
T = input()

LOG = max(1, (N - 1).bit_length())
size = 1 << LOG
INF = 1 << 30
# 単位元: 和 0, 接頭辞最小 +INF, 接頭辞最大 -INF
S = [0] * (2 * size)
MN = [INF] * (2 * size)
MX = [-INF] * (2 * size)
LZ = [0] * size
for i, ch in enumerate(T):
    v = 1 if ch == '(' else -1
    S[size + i] = MN[size + i] = MX[size + i] = v


def update(k):
    a, b = 2 * k, 2 * k + 1
    s = S[a]
    S[k] = s + S[b]
    x = s + MN[b]
    MN[k] = MN[a] if MN[a] < x else x
    x = s + MX[b]
    MX[k] = MX[a] if MX[a] > x else x


def apply(k):
    S[k] = -S[k]
    MN[k], MX[k] = -MX[k], -MN[k]
    if k < size:
        LZ[k] ^= 1


def push(k):
    if LZ[k]:
        apply(2 * k)
        apply(2 * k + 1)
        LZ[k] = 0


for k in range(size - 1, 0, -1):
    update(k)

out = []
for _ in range(Q):
    t, l, r = map(int, input().split())
    l += size - 1
    r += size
    for i in range(LOG, 0, -1):
        if ((l >> i) << i) != l:
            push(l >> i)
        if ((r >> i) << i) != r:
            push((r - 1) >> i)
    if t == 1:
        l2, r2 = l, r
        while l2 < r2:
            if l2 & 1:
                apply(l2)
                l2 += 1
            if r2 & 1:
                r2 -= 1
                apply(r2)
            l2 >>= 1
            r2 >>= 1
        for i in range(1, LOG + 1):
            if ((l >> i) << i) != l:
                update(l >> i)
            if ((r >> i) << i) != r:
                update((r - 1) >> i)
    else:
        # 左からの積 (sl, ml) と右からの積 (sr, mr) を別々に持つ
        sl, ml = 0, INF
        sr, mr = 0, INF
        while l < r:
            if l & 1:
                x = sl + MN[l]
                if x < ml:
                    ml = x
                sl += S[l]
                l += 1
            if r & 1:
                r -= 1
                x = S[r] + mr
                mr = MN[r] if MN[r] < x else x
                sr += S[r]
            l >>= 1
            r >>= 1
        m = ml if ml < sl + mr else sl + mr
        out.append('Yes' if sl + sr == 0 and m >= 0 else 'No')
print('\n'.join(out))
