N, K = map(int, input().split())
# 最大値がちょうど m の数列は m^K - (m-1)^K 個
ans = 0
for m in range(1, N + 1):
    ans += m * (m**K - (m - 1)**K)
print(ans % 998244353)
