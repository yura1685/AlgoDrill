from itertools import combinations

MOD = 998244353
N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
cnt = [0] * N
for S in combinations(range(M), N - 1):
    uf = list(range(N))

    def find(x):
        while uf[x] != x:
            x = uf[x]
        return x

    ok = True
    for i in S:
        a, b = find(E[i][0] - 1), find(E[i][1] - 1)
        if a == b:
            ok = False
            break
        uf[a] = b
    if ok:
        cnt[sum(1 for i in S if E[i][2] == 1)] += 1
print(*(c % MOD for c in cnt))
