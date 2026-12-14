N, Q = map(int, input().split())
A = list(map(int, input().split()))
for _ in range(Q):
    l, r, k = map(int, input().split())
    print(sorted(A[l - 1:r])[k - 1])
