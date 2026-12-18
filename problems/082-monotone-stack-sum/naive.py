N = int(input())
A = list(map(int, input().split()))
s = 0
for l in range(N):
    mx = mn = A[l]
    for r in range(l, N):
        mx = max(mx, A[r])
        mn = min(mn, A[r])
        s += mx - mn
print(s)
