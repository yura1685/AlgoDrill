MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split()))
for i in range(N):
    cnt = 0
    for S in range(1 << N):
        if S >> i & 1:
            continue
        if sum(A[k] for k in range(N) if S >> k & 1) == M:
            cnt += 1
    print(cnt % MOD)
