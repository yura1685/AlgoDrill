N, Q = map(int, input().split())
A = list(map(int, input().split()))
queries = [[] for _ in range(N + 1)]
for j in range(Q):
    l, r = map(int, input().split())
    queries[r].append((l, j))

B = 20
basis = [0] * B  # basis[h] : 最上位ビットが h の基底ベクトル
pos = [0] * B    # その基底ベクトルの位置（なるべく右のものを残す）
ans = [0] * Q
for r in range(1, N + 1):
    x, p = A[r - 1], r
    while x:
        h = x.bit_length() - 1
        if not basis[h]:
            basis[h], pos[h] = x, p
            break
        if pos[h] < p:  # より右にあるほうを基底に残し、古いほうを下へ流す
            basis[h], x = x, basis[h]
            pos[h], p = p, pos[h]
        x ^= basis[h]
    for l, j in queries[r]:
        res = 0
        for h in range(B - 1, -1, -1):
            if pos[h] >= l and res ^ basis[h] > res:
                res ^= basis[h]
        ans[j] = res
print(*ans, sep='\n')
