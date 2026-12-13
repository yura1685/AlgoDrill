MOD = 998244353
N = int(input())
A = list(map(int, input().split()))

# 座標圧縮
vals = sorted(set(A))
rank = {v: i + 1 for i, v in enumerate(vals)}
K = len(vals)


def lis_ending(B):
    """各 i について (B[i] で終わる最長狭義増加部分列の長さ, その個数) を返す。

    BIT の各ノードに (長さ, 個数) を持ち、「長さが長い方を採用、同じなら個数を足す」で合成する。
    """
    bl = [0] * (K + 1)
    bc = [0] * (K + 1)
    res_l = [0] * len(B)
    res_c = [0] * len(B)
    for i, x in enumerate(B):
        # x 未満（rank が x - 1 以下）の中で最良のものを求める
        bestl, bestc = 0, 1
        j = x - 1
        while j > 0:
            if bl[j] > bestl:
                bestl, bestc = bl[j], bc[j]
            elif bl[j] == bestl and bestl > 0:
                bestc += bc[j]
            j -= j & -j
        l, c = bestl + 1, bestc % MOD
        res_l[i] = l
        res_c[i] = c
        j = x
        while j <= K:
            if bl[j] < l:
                bl[j], bc[j] = l, c
            elif bl[j] == l:
                bc[j] = (bc[j] + c) % MOD
            j += j & -j
    return res_l, res_c


R = [rank[a] for a in A]
fl, fc = lis_ending(R)
# 後ろから見て「A[i] から始まる最長増加部分列」= 反転・値の大小も反転した列で終わるもの
gl, gc = lis_ending([K + 1 - r for r in reversed(R)])
gl.reverse()
gc.reverse()

L = max(fl)
total = sum(c for l, c in zip(fl, fc) if l == L) % MOD
ans = [fc[i] * gc[i] % MOD if fl[i] + gl[i] - 1 == L else 0 for i in range(N)]
print(L, total)
print(*ans)
