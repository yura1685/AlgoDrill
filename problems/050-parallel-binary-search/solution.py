N, M, K = map(int, input().split())
O = list(map(int, input().split()))
P = list(map(int, input().split()))
E = [tuple(map(int, input().split())) for _ in range(K)]
own = [[] for _ in range(N)]
for k in range(M):
    own[O[k] - 1].append(k + 1)


def run(mids):
    # すべての農家 j について「mids[j] 日目の終わりに収穫が P[j] 以上か」を、日を 1 回だけ順に進めて判定する
    # 区画ごとの収穫は、区間加算・一点取得の BIT（差分を持つ）で管理する
    bit = [0] * (M + 2)
    by_day = [[] for _ in range(K)]
    for j in range(N):
        if mids[j] < K:
            by_day[mids[j]].append(j)
    res = [False] * N
    for d in range(K):
        l, r, a = E[d]
        i = l
        while i <= M:
            bit[i] += a
            i += i & -i
        i = r + 1
        while i <= M:
            bit[i] -= a
            i += i & -i
        for j in by_day[d]:
            need = P[j]
            s = 0
            for k in own[j]:
                i = k
                while i:
                    s += bit[i]
                    i -= i & -i
                if s >= need:
                    break
            res[j] = s >= need
    return res


# 答えは [lo, hi] の範囲（hi = K は「達成しない」）
lo = [0] * N
hi = [K] * N
while True:
    mids = [(lo[j] + hi[j]) // 2 if lo[j] < hi[j] else K for j in range(N)]
    if all(lo[j] >= hi[j] for j in range(N)):
        break
    ok = run(mids)
    for j in range(N):
        if lo[j] < hi[j]:
            if ok[j]:
                hi[j] = mids[j]
            else:
                lo[j] = mids[j] + 1
print('\n'.join(str(lo[j] + 1 if lo[j] < K else -1) for j in range(N)))
