N, Q, K, D = map(int, input().split())
n = N - D  # 体のサイズは 1, ..., n

size = 1
while size < n:
    size *= 2
# 数列 c_s - K の、和・左端からの最大・右端までの最大・部分列の和の最大（空でもよい）
total = [-K] * (2 * size)
pre = [0] * (2 * size)
suf = [0] * (2 * size)
best = [0] * (2 * size)
for v in range(size - 1, 0, -1):  # はじめは誰もいないので、和以外は 0
    total[v] = total[2 * v] + total[2 * v + 1]

ans = []
for _ in range(Q):
    s, x = map(int, input().split())
    v = size + s - 1
    total[v] += x
    pre[v] = suf[v] = best[v] = max(0, total[v])
    v //= 2
    while v:
        l, r = 2 * v, 2 * v + 1
        total[v] = total[l] + total[r]
        pre[v] = max(pre[l], total[l] + pre[r])
        suf[v] = max(suf[r], total[r] + suf[l])
        best[v] = max(best[l], best[r], suf[l] + pre[r])
        v //= 2
    ans.append('Yes' if best[1] <= K * D else 'No')
print('\n'.join(ans))
