# E_0, ..., E_{N-1} の連立一次方程式を有理数でガウスの消去法で解く
from fractions import Fraction

MOD = 998244353
N, M, K = map(int, input().split())
X = set(map(int, input().split())) if K > 0 else set()
# 変数: E_0..E_{N-1}（ふりだしに戻るマスは E_0 と同じなので使わない）
mat = [[Fraction(0)] * (N + 1) for _ in range(N)]
for i in range(N):
    mat[i][i] += 1
    if i in X:
        mat[i][0] -= 1  # E_i = E_0
        continue
    mat[i][N] += 1
    for d in range(1, M + 1):
        j = i + d
        if j >= N:
            continue
        k = 0 if j in X else j
        mat[i][k] -= Fraction(1, M)
# 消去
n = N
ok = True
for c in range(n):
    p = next((r for r in range(c, n) if mat[r][c] != 0), None)
    if p is None:
        ok = False
        break
    mat[c], mat[p] = mat[p], mat[c]
    pv = mat[c][c]
    mat[c] = [v / pv for v in mat[c]]
    for r in range(n):
        if r != c and mat[r][c] != 0:
            f = mat[r][c]
            mat[r] = [a - f * b for a, b in zip(mat[r], mat[c])]
if not ok:
    print(-1)
else:
    e = mat[0][N]
    print(e.numerator % MOD * pow(e.denominator, MOD - 2, MOD) % MOD)
