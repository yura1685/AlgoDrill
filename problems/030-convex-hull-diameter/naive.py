N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
print(max((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a in P for b in P))
