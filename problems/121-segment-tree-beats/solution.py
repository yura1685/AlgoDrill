N, Q = map(int, input().split())
A = list(map(int, input().split()))

size = 1
while size < N:
    size *= 2
max1 = [-1] * (2 * size)  # 最大値
max2 = [-1] * (2 * size)  # 最大値より真に小さい値の中の最大値（なければ -1）
cnt = [0] * (2 * size)    # 最大値の個数
total = [0] * (2 * size)  # 和


def pull(v):
    l, r = 2 * v, 2 * v + 1
    total[v] = total[l] + total[r]
    a, b = max1[l], max1[r]
    if a == b:
        max1[v], cnt[v] = a, cnt[l] + cnt[r]
        max2[v] = max(max2[l], max2[r])
    elif a > b:
        max1[v], cnt[v] = a, cnt[l]
        max2[v] = max(max2[l], b)
    else:
        max1[v], cnt[v] = b, cnt[r]
        max2[v] = max(a, max2[r])


def push(v):
    # 親の最大値より大きい最大値を持つ子には、最大値の値下げがまだ伝わっていない
    x = max1[v]
    for c in (2 * v, 2 * v + 1):
        if max1[c] > x:
            total[c] -= (max1[c] - x) * cnt[c]
            max1[c] = x


def chmin(v, lo, hi, l, r, x):
    # ノード v は区間 [lo, hi) に対応する
    if hi <= l or r <= lo or max1[v] <= x:
        return
    if l <= lo and hi <= r and max2[v] < x:
        total[v] -= (max1[v] - x) * cnt[v]
        max1[v] = x
        return
    push(v)
    mid = (lo + hi) // 2
    chmin(2 * v, lo, mid, l, r, x)
    chmin(2 * v + 1, mid, hi, l, r, x)
    pull(v)


def get_sum(v, lo, hi, l, r):
    if hi <= l or r <= lo:
        return 0
    if l <= lo and hi <= r:
        return total[v]
    push(v)
    mid = (lo + hi) // 2
    return get_sum(2 * v, lo, mid, l, r) + get_sum(2 * v + 1, mid, hi, l, r)


def get_max(v, lo, hi, l, r):
    if hi <= l or r <= lo:
        return -1
    if l <= lo and hi <= r:
        return max1[v]
    push(v)
    mid = (lo + hi) // 2
    return max(get_max(2 * v, lo, mid, l, r), get_max(2 * v + 1, mid, hi, l, r))


for i in range(N):
    max1[size + i] = total[size + i] = A[i]
    cnt[size + i] = 1
for v in range(size - 1, 0, -1):
    pull(v)

ans = []
for _ in range(Q):
    q = list(map(int, input().split()))
    l, r = q[1] - 1, q[2]
    if q[0] == 1:
        chmin(1, 0, size, l, r, q[3])
    elif q[0] == 2:
        ans.append(get_sum(1, 0, size, l, r))
    else:
        ans.append(get_max(1, 0, size, l, r))
print(*ans, sep='\n')
