from bisect import bisect_left

N = int(input())
R = [tuple(map(int, input().split())) for _ in range(N)]

ys = sorted(set(y for _, y1, _, y2 in R for y in (y1, y2)))
m = len(ys) - 1  # 葉 i は y 方向の区間 [ys[i], ys[i+1])
size = 1
while size < max(m, 1):
    size *= 2
# full[k]: ノード k が表す y の長さ、cnt[k]: ノード k の区間を「丸ごと」覆う長方形の数
# cov[k]: ノード k の区間のうち、ノード k 以下に記録された長方形で覆われている長さ
full = [0] * (2 * size)
for i in range(m):
    full[size + i] = ys[i + 1] - ys[i]
for k in range(size - 1, 0, -1):
    full[k] = full[2 * k] + full[2 * k + 1]
cnt = [0] * (2 * size)
cov = [0] * (2 * size)


def update(l, r, d):
    """葉の区間 [l, r) に d (+1 / -1) を加える。遅延伝播はせず、cnt はノードに置いたままにする"""
    l += size
    r += size
    l0, r0 = l, r - 1
    while l < r:
        if l & 1:
            cnt[l] += d
            cov[l] = full[l] if cnt[l] else (0 if l >= size else cov[2 * l] + cov[2 * l + 1])
            l += 1
        if r & 1:
            r -= 1
            cnt[r] += d
            cov[r] = full[r] if cnt[r] else (0 if r >= size else cov[2 * r] + cov[2 * r + 1])
        l >>= 1
        r >>= 1
    # 端の葉から根までの祖先を計算し直す（cov[k] = full[k] if cnt[k] else 子の和）
    # 2 本の経路は途中で合流するので、合流後は 1 本だけたどる
    l0 >>= 1
    r0 >>= 1
    while l0 != r0:
        cov[l0] = full[l0] if cnt[l0] else cov[2 * l0] + cov[2 * l0 + 1]
        cov[r0] = full[r0] if cnt[r0] else cov[2 * r0] + cov[2 * r0 + 1]
        l0 >>= 1
        r0 >>= 1
    while l0:
        cov[l0] = full[l0] if cnt[l0] else cov[2 * l0] + cov[2 * l0 + 1]
        l0 >>= 1


ev = []
for x1, y1, x2, y2 in R:
    a = bisect_left(ys, y1)
    b = bisect_left(ys, y2)
    ev.append((x1, 1, a, b))
    ev.append((x2, -1, a, b))
ev.sort()

area = 0
prev_x = ev[0][0]
for x, d, a, b in ev:
    area += cov[1] * (x - prev_x)
    prev_x = x
    update(a, b, d)
print(area)
