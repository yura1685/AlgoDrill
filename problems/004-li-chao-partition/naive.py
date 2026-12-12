N, C = map(int, input().split())
A = list(map(int, input().split()))
P = [0]
for a in A:
    P.append(P[-1] + a)
dp = [0] + [None] * N
for j in range(1, N + 1):
    dp[j] = min(dp[i] + (P[j] - P[i]) ** 2 + C for i in range(j))
print(dp[N])
