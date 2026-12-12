N, Q = map(int, input().split())
A = list(map(int, input().split()))

# 掃き出し法で線形基底を作る（basis[b] は最上位ビットが b の基底）
basis = [0] * 60
for a in A:
    for b in range(59, -1, -1):
        if not (a >> b) & 1:
            continue
        if basis[b] == 0:
            basis[b] = a
            break
        a ^= basis[b]

# 被約階段形にする：各基底の最上位ビットを、他の基底からすべて消す
for b in range(60):
    if basis[b] == 0:
        continue
    for c in range(b + 1, 60):
        if (basis[c] >> b) & 1:
            basis[c] ^= basis[b]
red = [x for x in basis if x]  # 最上位ビットの昇順
r = len(red)

out = []
for _ in range(Q):
    k = int(input())
    # 各値はちょうど 2^(N-r) 回ずつ現れる
    t = (k - 1) >> (N - r)
    # t の 2 進表記で立っているビットに対応する基底を XOR する
    x = 0
    i = 0
    while t:
        if t & 1:
            x ^= red[i]
        t >>= 1
        i += 1
    out.append(x)
print('\n'.join(map(str, out)))
