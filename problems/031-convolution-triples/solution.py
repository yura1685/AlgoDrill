N = int(input())
A = list(map(int, input().split()))
V = max(A)
cnt = [0] * (V + 1)
for a in A:
    cnt[a] += 1

# conv[s] = Σ_{x + y = s} cnt[x] cnt[y] を畳み込みで求める。
# Python では「多項式を大きな整数に詰めて掛け算する」方法（Kronecker substitution）が速い。
# 係数は N^2 <= 4e10 < 2^40 なので、1 係数あたり 5 バイト（40 ビット）の枠に入れる
W = 5
packed = int.from_bytes(b''.join(c.to_bytes(W, 'little') for c in cnt), 'little')
sq = (packed * packed).to_bytes(W * (2 * V + 2), 'little')
conv = [int.from_bytes(sq[W * s:W * s + W], 'little') for s in range(2 * V + 1)]

# A_i + A_j = A_k となる (i < j) の組の数: 順序付きの組 conv[s] から i = j の分を引いて 2 で割る
ans = 0
for v in range(1, V + 1):
    if cnt[v]:
        pairs = conv[v] - (cnt[v // 2] if v % 2 == 0 else 0)
        ans += cnt[v] * (pairs // 2)
print(ans)
