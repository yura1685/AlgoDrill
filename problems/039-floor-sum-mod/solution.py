def floor_sum(n, m, a, b):
    # Σ_{i=0}^{n-1} floor((a i + b) / m)
    ans = 0
    while True:
        if a >= m:
            ans += (n - 1) * n // 2 * (a // m)
            a %= m
        if b >= m:
            ans += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            break
        n, b = divmod(y, m)
        m, a = a, m
    return ans


T = int(input())
out = []
for _ in range(T):
    N, M, A, B = map(int, input().split())
    out.append(A * (N * (N - 1) // 2) + B * N - M * floor_sum(N, M, A, B))
print('\n'.join(map(str, out)))
