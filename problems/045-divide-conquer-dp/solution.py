N, K = map(int, input().split())
A = list(map(int, input().split()))

# cost(l, r) = A[l:r] の中の同じ値の組の個数。区間の端を動かして計算する（Mo と同じ要領）
cnt = [0] * (N + 1)
state = [0, 0, 0]  # 現在の区間 [L, R) と、その中の組の個数


def cost(l, r):
    L, R, c = state
    while R < r:
        x = A[R]
        c += cnt[x]
        cnt[x] += 1
        R += 1
    while L > l:
        L -= 1
        x = A[L]
        c += cnt[x]
        cnt[x] += 1
    while R > r:
        R -= 1
        x = A[R]
        cnt[x] -= 1
        c -= cnt[x]
    while L < l:
        x = A[L]
        cnt[x] -= 1
        c -= cnt[x]
        L += 1
    state[0], state[1], state[2] = L, R, c
    return c


INF = float('inf')
prev = [INF] * (N + 1)
prev[0] = 0
for k in range(1, K + 1):
    cur = [INF] * (N + 1)

    # cur[i] (lo <= i <= hi) を、最適な分割点が [optlo, opthi] にあると分かっている状態で求める
    def rec(lo, hi, optlo, opthi):
        if lo > hi:
            return
        mid = (lo + hi) // 2
        best, bj = INF, optlo
        for j in range(optlo, min(mid - 1, opthi) + 1):
            if prev[j] == INF:
                continue
            v = prev[j] + cost(j, mid)
            if v < best:
                best, bj = v, j
        cur[mid] = best
        rec(lo, mid - 1, optlo, bj)
        rec(mid + 1, hi, bj, opthi)

    rec(k, N, k - 1, N - 1)
    prev = cur
print(prev[N])
