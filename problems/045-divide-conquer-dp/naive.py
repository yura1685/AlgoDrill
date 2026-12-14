N, K = map(int, input().split())
A = list(map(int, input().split()))


def cost(l, r):
    seg = A[l:r]
    return sum(1 for i in range(len(seg)) for j in range(i + 1, len(seg)) if seg[i] == seg[j])


INF = float('inf')
dp = [[INF] * (N + 1) for _ in range(K + 1)]
dp[0][0] = 0
for k in range(1, K + 1):
    for i in range(1, N + 1):
        for j in range(i):
            if dp[k - 1][j] < INF:
                dp[k][i] = min(dp[k][i], dp[k - 1][j] + cost(j, i))
print(dp[K][N])
