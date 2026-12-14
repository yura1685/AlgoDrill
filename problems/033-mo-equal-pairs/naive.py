N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    l, r = map(int, input().split())
    s = 0
    for x in range(l - 1, r):
        for y in range(x + 1, r):
            if A[x] == A[y]:
                s += 1
    print(s)
