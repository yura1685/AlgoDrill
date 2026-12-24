N, Q = map(int, input().split())
water = [0] * (N + 1)
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        for i in range(1, N + 1):
            if i % q[1] == q[2]:
                water[i] += q[3]
    else:
        print(water[q[1]])
