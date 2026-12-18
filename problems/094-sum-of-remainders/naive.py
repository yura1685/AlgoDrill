N, M = map(int, input().split())
print(sum(N % i for i in range(1, M + 1)) % 998244353)
