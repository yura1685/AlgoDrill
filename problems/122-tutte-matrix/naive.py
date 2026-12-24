N, M = map(int, input().split())
adj = [0] * N
for _ in range(M):
    u, v = map(int, input().split())
    adj[u - 1] |= 1 << (v - 1)
    adj[v - 1] |= 1 << (u - 1)
# dp[S] : S に含まれる人だけで作れるペアの個数の最大値
dp = [0] * (1 << N)
for S in range(1, 1 << N):
    i = S.bit_length() - 1  # 番号が一番大きい人のペアの相手を試す
    rest = S ^ (1 << i)
    dp[S] = dp[rest]
    for j in range(i):
        if rest >> j & 1 and adj[i] >> j & 1:
            dp[S] = max(dp[S], dp[rest ^ (1 << j)] + 1)
print(dp[-1])
