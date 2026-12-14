from math import gcd

Q = int(input())
for _ in range(Q):
    n, m, k = map(int, input().split())
    print(sum(1 for a in range(1, n + 1) for b in range(1, m + 1) if gcd(a, b) == k))
