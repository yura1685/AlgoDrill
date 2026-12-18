N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
best = 0
for mask in range(1 << M):
    k = bin(mask).count('1')
    if k <= best:
        continue
    sel = [E[j] for j in range(M) if mask >> j & 1]
    if len({c for _, _, c in sel}) != k:
        continue
    par = list(range(N + 1))

    def find(x):
        while par[x] != x:
            x = par[x]
        return x

    ok = True
    for a, b, _ in sel:
        ra, rb = find(a), find(b)
        if ra == rb:
            ok = False
            break
        par[ra] = rb
    if ok:
        best = k
print(best)
