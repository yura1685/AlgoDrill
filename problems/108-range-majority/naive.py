N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    l, r = map(int, input().split())
    B = A[l - 1:r]
    res = -1
    for x in B:
        if 2 * B.count(x) > len(B):
            res = x
    print(res)
