N = int(input())
C = [list(map(int, input().split())) for _ in range(N)]

# score[S] = 集合 S をひとつのグループにしたときの得点（S 内の組の C の和）
# 最下位ビット v を除いた集合 T から score[S] = score[T] + Σ_{u ∈ T} C[v][u] と求める
full = 1 << N
score = [0] * full
for S in range(1, full):
    v = (S & -S).bit_length() - 1
    T = S & (S - 1)
    s = score[T]
    row = C[v]
    t = T
    while t:
        u = (t & -t).bit_length() - 1
        s += row[u]
        t &= t - 1
    score[S] = s

# dp[S] = 集合 S をいくつかのグループに分けるときの得点の最大値
# S の最下位ビットを含むグループ G を決めて、残り S \ G は dp で（部分集合の部分集合の列挙で O(3^N)）
dp = [0] * full
for S in range(1, full):
    low = S & -S
    rest = S ^ low
    best = score[S]
    sub = (rest - 1) & rest  # rest の真部分集合を大きい順に（G = sub | low）
    while True:
        G = sub | low
        c = score[G] + dp[S ^ G]
        if c > best:
            best = c
        if sub == 0:
            break
        sub = (sub - 1) & rest
    dp[S] = best
print(dp[full - 1])
