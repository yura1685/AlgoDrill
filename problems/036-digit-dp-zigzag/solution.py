L, R, M = map(int, input().split())
nxt = [[(10 * r + d) % M for r in range(M)] for d in range(10)]


def f(X):
    # 1 以上 X 以下の、M の倍数であるジグザグ数の個数
    if X <= 0:
        return 0
    D = list(map(int, str(X)))
    dp = [[0] * M for _ in range(10)]  # 自由な状態: dp[最後の数字][余り]
    tight_ok = True  # ここまで X と同じ prefix がジグザグか
    trem = 0  # その prefix の余り
    for i, x in enumerate(D):
        tot = [sum(col) for col in zip(*dp)]
        new = [[0] * M for _ in range(10)]
        for d in range(10):
            nd = new[d]
            od = dp[d]
            ix = nxt[d]
            for r in range(M):
                c = tot[r] - od[r]
                if c:
                    nd[ix[r]] += c
        if tight_ok:
            for d in range(1 if i == 0 else 0, x):
                if i > 0 and d == D[i - 1]:
                    continue
                new[d][(10 * trem + d) % M] += 1
        if i > 0:
            for d in range(1, 10):
                new[d][d % M] += 1
            if x == D[i - 1]:
                tight_ok = False
        trem = (10 * trem + x) % M
        dp = new
    res = sum(dp[d][0] for d in range(10))
    if tight_ok and trem == 0:
        res += 1
    return res


print(f(R) - f(L - 1))
