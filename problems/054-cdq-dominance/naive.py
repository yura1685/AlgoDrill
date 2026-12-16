N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
for i in range(N):
    print(sum(1 for j in range(N) if j != i and all(P[j][k] <= P[i][k] for k in range(3))))
