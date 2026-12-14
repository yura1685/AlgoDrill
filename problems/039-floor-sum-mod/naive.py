T = int(input())
for _ in range(T):
    N, M, A, B = map(int, input().split())
    print(sum((A * i + B) % M for i in range(N)))
