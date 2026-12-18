N = int(input())
S = input()


def is_lyndon(t):
    return all(t < t[i:] + t[:i] for i in range(1, len(t)))


# Lyndon 分解: 先頭から、Lyndon 語である最長の接頭辞を貪欲に取る
cnt = 0
i = 0
while i < N:
    j = max(j for j in range(i + 1, N + 1) if is_lyndon(S[i:j]))
    cnt += 1
    i = j
rots = [S[i:] + S[:i] for i in range(N)]
m = min(rots)
print(cnt, rots.index(m) + 1)
