N, K = map(int, input().split())
A = list(map(int, input().split()))

# 値と区間数をひとつの整数 (値 * SH + 区間数) にまとめて比較する。
# 値が等しければ区間数が多い方が大きくなる。
SH = 1 << 20
NEG = -(1 << 200)


def best(lam):
    """1 区間ごとに lam を引いたときの最大値と、そのときの最大区間数"""
    d0 = 0     # 直前の要素は区間に含まれない
    d1 = NEG   # 直前の要素で区間が続いている
    pen = lam * SH - 1
    for a in A:
        aa = a * SH
        n1 = (d0 if d0 > d1 else d1) + aa - pen  # 新しい区間を始める
        c1 = d1 + aa                             # 区間を伸ばす
        if c1 > n1:
            n1 = c1
        if d1 > d0:
            d0 = d1
        d1 = n1
    r = d0 if d0 > d1 else d1
    return r >> 20, r & (SH - 1)


# 区間数の最大値が K 以上となる最大の整数 lam を二分探索
lo, hi = -(10**15), 10**15  # best(lo) は区間数 N、best(hi) は区間数 0
while hi - lo > 1:
    mid = (lo + hi) // 2
    if best(mid)[1] >= K:
        lo = mid
    else:
        hi = mid
v, _ = best(lo)
print(v + lo * K)
