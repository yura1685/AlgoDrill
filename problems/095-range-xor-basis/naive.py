N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    l, r = map(int, input().split())
    basis = []
    for x in A[l - 1:r]:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    res = 0
    for b in basis:
        res = max(res, res ^ b)
    print(res)
