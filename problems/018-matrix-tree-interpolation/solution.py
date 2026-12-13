MOD = 998244353
N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]


def det(a):
    """mod 素数での行列式（ガウスの消去法）"""
    n = len(a)
    res = 1
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if a[r][c]:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != c:
            a[c], a[piv] = a[piv], a[c]
            res = -res
        pc = a[c]
        res = res * pc[c] % MOD
        inv = pow(pc[c], MOD - 2, MOD)
        for r in range(c + 1, n):
            ar = a[r]
            if ar[c]:
                f = ar[c] * inv % MOD
                a[r] = [(x - f * y) % MOD for x, y in zip(ar, pc)]
    return res % MOD


def count_trees(x):
    """赤い辺の重みを x、青い辺の重みを 1 としたときの重み付き全域木の総和（行列木定理）"""
    L = [[0] * N for _ in range(N)]
    for u, v, c in E:
        w = x if c == 1 else 1
        u -= 1
        v -= 1
        L[u][u] += w
        L[v][v] += w
        L[u][v] -= w
        L[v][u] -= w
    # 最後の行と列を除いた小行列の行列式
    return det([[y % MOD for y in row[:N - 1]] for row in L[:N - 1]])


# F(x) = Σ_k (赤い辺をちょうど k 本含む全域木の個数) x^k は N - 1 次以下の多項式
xs = list(range(N))
ys = [count_trees(x) for x in xs]

# ラグランジュ補間で係数を復元する: F(X) = Σ_i y_i Π_{j≠i} (X - x_j) / (x_i - x_j)
# まず全体の積 Π (X - x_j) を作り、各 i で (X - x_i) で割る
whole = [1]  # 係数は低次から
for xj in xs:
    nw = [0] * (len(whole) + 1)
    for d, c in enumerate(whole):
        nw[d + 1] = (nw[d + 1] + c) % MOD
        nw[d] = (nw[d] - c * xj) % MOD
    whole = nw
coef = [0] * N
for i, xi in enumerate(xs):
    # whole / (X - xi) を組立除法で求める（高次から）
    q = [0] * N
    carry = 0
    for d in range(N, 0, -1):
        carry = (whole[d] + carry * xi) % MOD
        q[d - 1] = carry
    denom = 1
    for j, xj in enumerate(xs):
        if j != i:
            denom = denom * (xi - xj) % MOD
    f = ys[i] * pow(denom, MOD - 2, MOD) % MOD
    for d in range(N):
        coef[d] = (coef[d] + f * q[d]) % MOD
print(*coef)
