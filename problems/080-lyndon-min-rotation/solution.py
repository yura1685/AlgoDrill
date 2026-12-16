N = int(input())
S = input()


def duval(s):
    # Lyndon 分解の各因子の開始位置
    n = len(s)
    starts = []
    i = 0
    while i < n:
        j, k = i + 1, i
        while j < n and s[k] <= s[j]:
            k = i if s[k] < s[j] else k + 1
            j += 1
        while i <= k:
            starts.append(i)
            i += j - k
    return starts


# 1. S の Lyndon 分解の因子の個数
cnt = len(duval(S))

# 2. 最小回転: S + S を Duval のアルゴリズムで分解し、
#    開始位置が N 未満の最後の「同じ因子の繰り返し」の先頭が答え
T = S + S
i = 0
best = 0
while i < N:
    best = i
    j, k = i + 1, i
    while j < 2 * N and T[k] <= T[j]:
        k = i if T[k] < T[j] else k + 1
        j += 1
    while i <= k:
        i += j - k
print(cnt, best + 1)
