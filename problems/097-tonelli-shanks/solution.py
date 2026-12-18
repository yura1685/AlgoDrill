T = int(input())
out = []
for _ in range(T):
    A, P = map(int, input().split())
    A %= P
    if A == 0 or P == 2:
        out.append(A)
        continue
    if pow(A, (P - 1) // 2, P) != 1:  # オイラーの規準：平方非剰余
        out.append(-1)
        continue
    # P - 1 = Q * 2^S（Q は奇数）
    Q, S = P - 1, 0
    while Q % 2 == 0:
        Q //= 2
        S += 1
    # 平方非剰余 z を探す
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1:
        z += 1
    # Tonelli-Shanks 法
    M = S
    c = pow(z, Q, P)
    t = pow(A, Q, P)
    R = pow(A, (Q + 1) // 2, P)
    while t != 1:
        # t^(2^i) = 1 となる最小の i
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % P
            i += 1
        b = pow(c, 1 << (M - i - 1), P)
        M = i
        c = b * b % P
        t = t * c % P
        R = R * b % P
    out.append(min(R, P - R))
print(*out, sep='\n')
