MOD = 998244353
N, L = map(int, input().split())
X = list(map(int, input().split()))

# dp[j, e] = [距離 s ごとの置き方の数]（かたまりが j 個、決まった旅の端が e 個）
dp = {(0, 0): [1] + [0] * L}
for i in range(N):
    new = {}
    for (j, e), row in dp.items():
        # 前の町からここまでの区間を 2j-e 回またぐ
        g = (2 * j - e) * (X[i] - X[i - 1]) if i else 0
        if g > L:
            continue
        for nj, ne, ways in ((j + 1, e, j + 1 - e),      # 新しいかたまり
                             (j, e, 2 * j - e),          # かたまりの端につなげる
                             (j - 1, e, j - 1),          # 2 つのかたまりをつなげる
                             (j + 1, e + 1, 2 - e),      # 新しいかたまりを作り、旅の端にする
                             (j, e + 1, 2 - e if j else 0)):  # かたまりにつなげ、旅の端にする
            if ways <= 0:
                continue
            if (nj, ne) not in new:
                new[nj, ne] = [0] * (L + 1)
            to = new[nj, ne]
            for s in range(L + 1 - g):
                if row[s]:
                    to[s + g] = (to[s + g] + row[s] * ways) % MOD
    # 距離がすべて L を超えた状態は捨てる
    dp = {key: row for key, row in new.items() if any(row)}
print(dp[1, 2][L] if (1, 2) in dp else 0)
