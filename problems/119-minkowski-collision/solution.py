N, M = map(int, input().split())
P = [tuple(map(int, input().split())) for _ in range(N)]
R = []
for _ in range(M):
    c, d = map(int, input().split())
    R.append((-c, -d))  # 原点について対称に移す（反時計回りの順番は変わらない）


def edges(poly):
    """一番下（同じ高さなら一番左）の頂点から反時計回りに、辺ベクトルを並べる"""
    n = len(poly)
    s = min(range(n), key=lambda i: (poly[i][1], poly[i][0]))
    res = []
    for k in range(n):
        x1, y1 = poly[(s + k) % n]
        x2, y2 = poly[(s + k + 1) % n]
        res.append((x2 - x1, y2 - y1))
    return res


A, B = edges(P), edges(R)
# 2 つの辺の列を偏角順にマージしながら、原点を始点として面積の 2 倍を求める
i = j = 0
x = y = 0
area2 = 0
while i < N or j < M:
    if j == M or (i < N and A[i][0] * B[j][1] - A[i][1] * B[j][0] >= 0):
        dx, dy = A[i]
        i += 1
    else:
        dx, dy = B[j]
        j += 1
    area2 += x * dy - y * dx  # (x, y) と (x+dx, y+dy) の外積
    x += dx
    y += dy
print(area2)
