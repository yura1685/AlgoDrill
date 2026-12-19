N = int(input())
C = [tuple(map(int, input().split())) for _ in range(N)]
L = 1
for _, _, M in C:
    L *= M
for x in range(L):
    if all((A * x - B) % M == 0 for A, B, M in C):
        print(x % 998244353)
        break
else:
    print(-1)
