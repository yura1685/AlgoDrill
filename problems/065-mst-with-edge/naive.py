N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
for i in range(M):
    par = list(range(N + 1))

    def find(x):
        while par[x] != x:
            x = par[x]
        return x

    u, v, w = E[i]
    par[find(u)] = find(v)
    tot = w
    for j in sorted(range(M), key=lambda j: E[j][2]):
        a, b, c = E[j]
        ra, rb = find(a), find(b)
        if ra != rb:
            par[ra] = rb
            tot += c
    print(tot)
