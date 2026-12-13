MOD = 998244353
N = int(input())
A = list(map(int, input().split()))
best = 0
subs = []
for mask in range(1, 1 << N):
    idx = [i for i in range(N) if mask >> i & 1]
    if all(A[idx[j]] < A[idx[j + 1]] for j in range(len(idx) - 1)):
        if len(idx) > best:
            best = len(idx)
            subs = []
        if len(idx) == best:
            subs.append(idx)
cnt = [0] * N
for s in subs:
    for i in s:
        cnt[i] += 1
print(best, len(subs) % MOD)
print(*(c % MOD for c in cnt))
