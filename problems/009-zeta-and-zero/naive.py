N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    print(sum(1 for j in range(N) if j != i and A[i] & A[j] == 0))
