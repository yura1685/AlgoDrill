N, K = map(int, input().split())
S = input()

# 接尾辞配列（ダブリング）
rank = [ord(c) - 96 for c in S]  # 1..26
B = max(N, 26) + 1
k = 1
while True:
    key = [rank[i] * B + (rank[i + k] if i + k < N else 0) for i in range(N)]
    sa = sorted(range(N), key=key.__getitem__)
    new = [0] * N
    r = 1
    new[sa[0]] = 1
    for j in range(1, N):
        if key[sa[j]] != key[sa[j - 1]]:
            r += 1
        new[sa[j]] = r
    rank = new
    if r == N or k >= N:
        break
    k *= 2

# LCP 配列（Kasai）: lcp[j] = sa[j-1] と sa[j] の最長共通接頭辞
inv = [0] * N
for j, i in enumerate(sa):
    inv[i] = j
lcp = [0] * N
h = 0
for i in range(N):
    j = inv[i]
    if j == 0:
        h = 0
        continue
    p = sa[j - 1]
    while i + h < N and p + h < N and S[i + h] == S[p + h]:
        h += 1
    lcp[j] = h
    if h:
        h -= 1

ans = '-1'
for j in range(N):
    c = N - sa[j] - lcp[j]  # この接尾辞から新しく出てくる部分文字列の個数
    if K <= c:
        ans = S[sa[j]:sa[j] + lcp[j] + K]
        break
    K -= c
print(ans)
