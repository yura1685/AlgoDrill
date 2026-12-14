N = int(input())
A = list(map(int, input().split()))
ans = 0
for k in range(N):
    for i in range(N):
        for j in range(i + 1, N):
            if i != k and j != k and A[i] + A[j] == A[k]:
                ans += 1
print(ans)
