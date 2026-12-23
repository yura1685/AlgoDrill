from functools import cmp_to_key

N = int(input())
upper, lower = [], []  # 偏角が [0, 180) の点と [180, 360) の点
for _ in range(N):
    x, y = map(int, input().split())
    if y > 0 or (y == 0 and x > 0):
        upper.append((x, y))
    else:
        lower.append((x, y))


def compare(p, q):
    # 同じ半分の中では、外積が正なら p が先
    return -1 if p[0] * q[1] - p[1] * q[0] > 0 else 1


upper.sort(key=cmp_to_key(compare))
lower.sort(key=cmp_to_key(compare))
P = upper + lower  # 偏角の昇順

ans = N * (N - 1) * (N - 2) // 6
j = 1  # P[i+1], ..., P[j-1] が、i から反時計回りに 180 度以下の範囲にある
for i in range(N):
    if j <= i:
        j = i + 1
    x, y = P[i]
    while j < i + N:
        x2, y2 = P[j] if j < N else P[j - N]
        if x * y2 - x2 * y < 0:
            break
        j += 1
    c = j - i - 1
    ans -= c * (c - 1) // 2
print(ans)
