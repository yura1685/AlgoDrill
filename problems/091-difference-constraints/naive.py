from itertools import product

N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
W = max(1, max(abs(w) for _, _, w in E))
# x_1 = 0 に固定して、十分広い範囲の整数の位置をすべて試す
R = 3 * (N - 1) * W + 1
best = None
for rest in product(range(-R, R + 1), repeat=N - 1):
    x = (0,) + rest
    if all(x[v - 1] - x[u - 1] <= w for u, v, w in E):
        if best is None or x[N - 1] > best:
            best = x[N - 1]
if best is None:
    print('IMPOSSIBLE')
elif best > (N - 1) * W:
    print('INFINITY')
else:
    print(best)
