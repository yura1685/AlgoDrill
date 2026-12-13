N = int(input())
R = [tuple(map(int, input().split())) for _ in range(N)]
xs = sorted(set(x for x1, _, x2, _ in R for x in (x1, x2)))
ys = sorted(set(y for _, y1, _, y2 in R for y in (y1, y2)))
area = 0
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        cx, cy = xs[i], ys[j]
        if any(x1 <= cx < x2 and y1 <= cy < y2 for x1, y1, x2, y2 in R):
            area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
print(area)
