N, M, K = map(int, input().split())
O = list(map(int, input().split()))
P = list(map(int, input().split()))
val = [0] * M
ans = [-1] * N
for d in range(1, K + 1):
    l, r, a = map(int, input().split())
    for k in range(l - 1, r):
        val[k] += a
    tot = [0] * N
    for k in range(M):
        tot[O[k] - 1] += val[k]
    for j in range(N):
        if ans[j] == -1 and tot[j] >= P[j]:
            ans[j] = d
print('\n'.join(map(str, ans)))
