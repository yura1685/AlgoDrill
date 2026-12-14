N, Q = map(int, input().split())
A = list(map(int, input().split()))
queries = []
for j in range(Q):
    l, r = map(int, input().split())
    queries.append((l - 1, r, j))  # 半開区間 [l, r)

# ブロック幅 B ≈ N / sqrt(Q)、ブロックの偶奇で r の向きを変える
B = max(1, int(N / Q ** 0.5))
queries.sort(key=lambda q: (q[0] // B, q[1] if (q[0] // B) % 2 == 0 else -q[1]))

cnt = [0] * (N + 1)
ans = [0] * Q
L = R = 0
cur = 0
for l, r, j in queries:
    # 先に区間を広げてから縮める
    while R < r:
        c = A[R]
        cur += cnt[c]
        cnt[c] += 1
        R += 1
    while L > l:
        L -= 1
        c = A[L]
        cur += cnt[c]
        cnt[c] += 1
    while R > r:
        R -= 1
        c = A[R]
        cnt[c] -= 1
        cur -= cnt[c]
    while L < l:
        c = A[L]
        cnt[c] -= 1
        cur -= cnt[c]
        L += 1
    ans[j] = cur
print('\n'.join(map(str, ans)))
