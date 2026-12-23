H, W, N = map(int, input().split())
rects = []
# 二次元いもす法：長方形の 4 隅にだけ記録する
D = [[0] * (W + 2) for _ in range(H + 2)]
for _ in range(N):
    a, b, c, d = map(int, input().split())
    rects.append((a, b, c, d))
    D[a][c] += 1
    D[a][d + 1] -= 1
    D[b + 1][c] -= 1
    D[b + 1][d + 1] += 1

# D を累積和で「覆う枚数」に直しながら、枚数がちょうど 1 のマスの個数の累積和 S を作る
S = [[0] * (W + 1) for _ in range(H + 1)]
for x in range(1, H + 1):
    up, cur = D[x - 1], D[x]
    s_up, s_cur = S[x - 1], S[x]
    row = 0   # D の x 行目の横方向の和
    ones = 0  # x 行目にある、枚数がちょうど 1 のマスの個数
    for y in range(1, W + 1):
        row += cur[y]
        cur[y] = row + up[y]
        if cur[y] == 1:
            ones += 1
        s_cur[y] = s_up[y] + ones

ans = []
for a, b, c, d in rects:
    ans.append(S[b][d] - S[a - 1][d] - S[b][c - 1] + S[a - 1][c - 1])
print(*ans, sep='\n')
