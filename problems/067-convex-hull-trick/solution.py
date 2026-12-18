from collections import deque

N, C = map(int, input().split())
X = list(map(int, input().split()))

dp = [0] * (N + 1)
lines = deque()  # (傾き, 切片)。傾きは単調減少


def add(a, b):
    while len(lines) >= 2:
        a1, b1 = lines[-2]
        a2, b2 = lines[-1]
        # (a2, b2) が包絡線に現れなくなるなら取り除く
        if (b - b2) * (a1 - a2) <= (b2 - b1) * (a2 - a):
            lines.pop()
        else:
            break
    lines.append((a, b))


for i in range(1, N + 1):
    x = X[i - 1]
    # 区切り j = i - 1 に対応する直線（最後のグループが停留所 i から始まる）
    add(-2 * x, dp[i - 1] + x * x)
    while len(lines) >= 2 and lines[1][0] * x + lines[1][1] <= lines[0][0] * x + lines[0][1]:
        lines.popleft()
    a, b = lines[0]
    dp[i] = x * x + C + a * x + b
print(dp[N])
