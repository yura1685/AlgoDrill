from fractions import Fraction

N, Q = map(int, input().split())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    G[a - 1].append(b - 1)
    G[b - 1].append(a - 1)
for _ in range(Q):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    # E[x] = 1 + (1/deg) Σ E[y]  (x != v),  E[v] = 0 をガウスの消去法で解く
    A = [[Fraction(0)] * (N + 1) for _ in range(N)]
    for x in range(N):
        A[x][x] = Fraction(1)
        if x != v:
            for y in G[x]:
                A[x][y] -= Fraction(1, len(G[x]))
            A[x][N] = Fraction(1)
    for c in range(N):
        p = next(r for r in range(c, N) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        inv = 1 / A[c][c]
        A[c] = [x * inv for x in A[c]]
        for r in range(N):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    print(A[u][N])
