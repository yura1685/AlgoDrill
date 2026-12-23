T = int(input())
for _ in range(T):
    A, B, C, D = map(int, input().split())
    q = 1
    while True:
        p = A * q // B + 1  # A/B より大きい、分母 q の最小の分数
        if p * D < C * q:
            print(p, q)
            break
        q += 1
