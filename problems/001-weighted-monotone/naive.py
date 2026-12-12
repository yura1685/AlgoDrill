# 座標圧縮した候補値上の O(N * M) DP
N = int(input())
A = list(map(int, input().split()))
W = list(map(int, input().split()))
vals = sorted(set(A))
INF = float('inf')
dp = [0] * len(vals)
for a, w in zip(A, W):
    best = INF
    ndp = []
    for j, x in enumerate(vals):
        best = min(best, dp[j])
        ndp.append(best + w * abs(x - a))
    dp = ndp
print(min(dp))
