N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    q = list(map(int, input().split()))
    l, r = q[1] - 1, q[2]
    if q[0] == 1:
        for i in range(l, r):
            A[i] = min(A[i], q[3])
    elif q[0] == 2:
        print(sum(A[l:r]))
    else:
        print(max(A[l:r]))
