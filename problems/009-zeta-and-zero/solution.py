B = 20
FULL = (1 << B) - 1
N = int(input())
A = list(map(int, input().split()))

# f[m] = (A_j == m となる j の個数)
f = [0] * (1 << B)
for a in A:
    f[a] += 1

# 高速ゼータ変換（部分集合和）: f[m] = (A_j ⊆ m となる j の個数)
for b in range(B):
    w = 1 << b
    for s in range(0, 1 << B, 2 * w):
        # f[s+w : s+2w] += f[s : s+w] をまとめて行う
        f[s + w:s + 2 * w] = map(int.__add__, f[s + w:s + 2 * w], f[s:s + w])

# A_i & A_j = 0  ⇔  A_j ⊆ (A_i の補集合)
# A_i = 0 のときは j = i も数えてしまうので 1 引く
print('\n'.join(str(f[FULL ^ a] - (a == 0)) for a in A))
