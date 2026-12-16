from collections import deque

N, K = map(int, input().split())
C = [0] + list(map(int, input().split())) + [0]  # 位置 0 と N + 1 は費用 0

dp = [0] * (N + 2)
dq = deque([0])  # dp の値が単調増加になるように添字を持つ
for i in range(1, N + 2):
    while dq[0] < i - K:
        dq.popleft()
    dp[i] = C[i] + dp[dq[0]]
    while dq and dp[dq[-1]] >= dp[i]:
        dq.pop()
    dq.append(i)
print(dp[N + 1])
