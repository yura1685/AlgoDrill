N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    l, r = map(int, input().split())
    print(len(set(A[l - 1:r])))
