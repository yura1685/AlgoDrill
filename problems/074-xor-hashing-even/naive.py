N = int(input())
A = list(map(int, input().split()))
ans = 0
for l in range(N):
    odd = set()
    for r in range(l, N):
        odd ^= {A[r]}
        if not odd:
            ans += 1
print(ans)
