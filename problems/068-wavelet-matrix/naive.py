N, Q = map(int, input().split())
A = list(map(int, input().split()))
last = 0
for _ in range(Q):
    l, r, a, b = (int(t) ^ last for t in input().split())
    last = sum(1 for i in range(l - 1, r) if a <= A[i] <= b)
    print(last)
