N, Q = map(int, input().split())
S = input()
T = '#' + '#'.join(S) + '#'
M = len(T)

# rad[i] - 1 = T[i] を中心とする最長の回文の、中心から端までの距離
rad = [0] * M
i = j = 0
while i < M:
    while i - j >= 0 and i + j < M and T[i - j] == T[i + j]:
        j += 1
    rad[i] = j
    k = 1
    while i - k >= 0 and k + rad[i - k] < j:
        rad[i + k] = rad[i - k]
        k += 1
    i += k
    j -= k

out = []
for _ in range(Q):
    l, r = map(int, input().split())
    l -= 1
    r -= 1
    out.append('Yes' if rad[l + r + 1] - 1 >= r - l else 'No')
print('\n'.join(out))
