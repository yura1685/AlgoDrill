N, C = map(int, input().split())
A = list(map(int, input().split()))

P = [0] * (N + 1)
for i in range(N):
    P[i + 1] = P[i] + A[i]

# Li Chao Tree（クエリ点 = 累積和の値を座標圧縮）
xs = sorted(set(P))
idx = {x: i for i, x in enumerate(xs)}
size = 1
while size < len(xs):
    size *= 2
xs += [xs[-1]] * (size - len(xs))
INF = float('inf')
la = [0] * (2 * size)    # 傾き
lb = [INF] * (2 * size)  # 切片（INF は「直線なし」）


def add_line(a, b):
    k, lo, hi = 1, 0, size  # ノード k は xs[lo:hi] を担当
    while True:
        mid = (lo + hi) // 2
        xl, xm, xr = xs[lo], xs[mid], xs[hi - 1]
        ca, cb = la[k], lb[k]
        if cb == INF:
            la[k], lb[k] = a, b
            return
        fl = a * xl + b < ca * xl + cb
        fm = a * xm + b < ca * xm + cb
        fr = a * xr + b < ca * xr + cb
        if fl and fr:
            la[k], lb[k] = a, b
            return
        if not fl and not fr:
            return
        if fm:
            la[k], lb[k], a, b = a, b, ca, cb
        if hi - lo == 1:
            return
        if fl != fm:
            k, hi = 2 * k, mid
        else:
            k, lo = 2 * k + 1, mid


def query(x):
    k = idx[x] + size
    res = INF
    while k:
        if lb[k] != INF:
            v = la[k] * x + lb[k]
            if v < res:
                res = v
        k //= 2
    return res


# dp[j] = min_i dp[i] + (P[j] - P[i])^2 + C
#       = P[j]^2 + C + min_i (-2 P[i] * P[j] + P[i]^2 + dp[i])
dp = 0
add_line(0, 0)
for j in range(1, N + 1):
    p = P[j]
    dp = p * p + C + query(p)
    add_line(-2 * p, p * p + dp)
print(dp)
