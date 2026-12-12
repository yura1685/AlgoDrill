N, K = map(int, input().split())
A = list(map(int, input().split()))
NEG = float('-inf')
# dp[k][s]: k 個の区間を使った、s=1 なら直前の要素で区間が開いている
d = [[NEG, NEG] for _ in range(K + 1)]
d[0][0] = 0
for a in A:
    n = [[NEG, NEG] for _ in range(K + 1)]
    for k in range(K + 1):
        n[k][0] = max(d[k])
        n[k][1] = max(n[k][1], d[k][1] + a)
        if k + 1 <= K:
            n[k + 1][1] = max(n[k + 1][1], max(d[k]) + a)
    d = n
print(max(d[K]))
