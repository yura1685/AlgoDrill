MOD = 998244353
H, W = map(int, input().split())
S = [input() for _ in range(H)]
if W > H:  # 幅の狭い向きにする（転置）
    S = [''.join(S[i][j] for i in range(H)) for j in range(W)]
    H, W = W, H

# マスを行優先の順に 1 つずつ見ていく。
# mask の bit j : いま見ているマス以降で、列 j の次に見るマスがすでに埋まっているか
dp = [0] * (1 << W)
dp[0] = 1
for i in range(H):
    for j in range(W):
        ndp = [0] * (1 << W)
        bit = 1 << j
        free_here = S[i][j] == '.'
        can_down = i + 1 < H and S[i + 1][j] == '.'
        can_right = j + 1 < W and S[i][j + 1] == '.'
        for mask, val in enumerate(dp):
            if not val:
                continue
            if mask & bit:  # すでに埋まっている（ブロックなら上で弾いているので来ない）
                ndp[mask ^ bit] = (ndp[mask ^ bit] + val) % MOD
            elif not free_here:  # ブロック
                ndp[mask] = (ndp[mask] + val) % MOD
            else:
                if can_down:  # 縦に置く：下のマスを埋める
                    ndp[mask | bit] = (ndp[mask | bit] + val) % MOD
                if can_right and not mask & (bit << 1):  # 横に置く：右のマスを埋める
                    nm = mask | (bit << 1)
                    ndp[nm] = (ndp[nm] + val) % MOD
        dp = ndp
print(dp[0])
