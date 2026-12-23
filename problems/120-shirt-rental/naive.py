N, Q, K, D = map(int, input().split())
c = [0] * (N + 1)
for _ in range(Q):
    s, x = map(int, input().split())
    c[s] += x
    # 体のサイズが小さい人から順に、着られる中で一番小さいシャツを貸す
    shirts = [K] * (N + 1)
    ok = True
    for t in range(1, N - D + 1):
        rest = c[t]
        for u in range(t, t + D + 1):
            use = min(rest, shirts[u])
            shirts[u] -= use
            rest -= use
        if rest > 0:
            ok = False
    print('Yes' if ok else 'No')
