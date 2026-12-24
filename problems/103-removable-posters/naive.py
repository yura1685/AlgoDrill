H, W, N = map(int, input().split())
rects = [tuple(map(int, input().split())) for _ in range(N)]
for i in range(N):
    cnt = 0
    a, b, c, d = rects[i]
    for x in range(a, b + 1):
        for y in range(c, d + 1):
            covered = False
            for j in range(N):
                if j != i:
                    p, q, r, s = rects[j]
                    if p <= x <= q and r <= y <= s:
                        covered = True
            if not covered:
                cnt += 1
    print(cnt)
