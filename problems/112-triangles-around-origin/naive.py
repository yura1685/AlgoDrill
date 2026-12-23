from itertools import combinations

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
ans = 0
for a, b, c in combinations(P, 3):
    s = [p[0] * q[1] - p[1] * q[0] for p, q in ((a, b), (b, c), (c, a))]
    if all(v > 0 for v in s) or all(v < 0 for v in s):
        ans += 1
print(ans)
