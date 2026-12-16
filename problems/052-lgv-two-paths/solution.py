MOD = 998244353
H, W = map(int, input().split())
C = [input() for _ in range(H)]


def paths_from(si, sj):
    # (si, sj) から各マスへの道の本数（右・下にだけ進む）
    dp = [[0] * W for _ in range(H)]
    if C[si][sj] == '#':
        return dp
    dp[si][sj] = 1
    for i in range(si, H):
        row = dp[i]
        up = dp[i - 1] if i > si else None
        ci = C[i]
        for j in range(sj, W):
            if ci[j] == '#':
                row[j] = 0
                continue
            v = row[j]
            if up is not None:
                v += up[j]
            if j > sj:
                v += row[j - 1]
            row[j] = v % MOD
    return dp


e1 = paths_from(0, 1)
e2 = paths_from(1, 0)
b1 = (H - 2, W - 1)
b2 = (H - 1, W - 2)
ans = e1[b1[0]][b1[1]] * e2[b2[0]][b2[1]] - e1[b2[0]][b2[1]] * e2[b1[0]][b1[1]]
print(ans % MOD)
