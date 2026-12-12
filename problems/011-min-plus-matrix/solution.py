from operator import add

N, M, Q = map(int, input().split())
INF = float('inf')
D = [[INF] * N for _ in range(N)]
for _ in range(M):
    u, v, w = map(int, input().split())
    if w < D[u - 1][v - 1]:
        D[u - 1][v - 1] = w


def mul(X, Y):
    """(min, +) 半環での行列積"""
    YT = list(zip(*Y))
    return [[min(map(add, row, col)) for col in YT] for row in X]


# pw[i] = D^(2^i)（(min, +) の意味での累乗）
pw = [D]
for _ in range(60):
    pw.append(mul(pw[-1], pw[-1]))
cols = [list(zip(*P)) for P in pw]

out = []
for _ in range(Q):
    s, t, K = map(int, input().split())
    # ベクトル × 行列 を log K 回行う（行列どうしの積は不要）
    vec = [INF] * N
    vec[s - 1] = 0
    i = 0
    while K:
        if K & 1:
            vec = [min(map(add, vec, col)) for col in cols[i]]
        K >>= 1
        i += 1
    r = vec[t - 1]
    out.append('IMPOSSIBLE' if r == INF else str(r))
print('\n'.join(out))
