MOD = 998244353
N, M = map(int, input().split())
S = input()
# 電球 i の方程式: (スイッチ j が電球 i を切り替えるなら x_j) の XOR = 1 - S_i
# 行を整数で表す: 第 (j + 1) ビットが x_j の係数、第 0 ビットが右辺
rows = [0] * N
for j in range(M):
    k, *lamps = map(int, input().split())
    b = 1 << (j + 1)
    for i in lamps:
        rows[i - 1] ^= b
for i in range(N):
    if S[i] == '0':
        rows[i] ^= 1

basis = {}  # 最上位ビット -> 行
ok = True
for r in rows:
    while r > 1:
        p = r.bit_length() - 1
        if p in basis:
            r ^= basis[p]
        else:
            basis[p] = r
            break
    if r == 1:  # 0 = 1 という矛盾
        ok = False
        break
print(pow(2, M - len(basis), MOD) if ok else 0)
