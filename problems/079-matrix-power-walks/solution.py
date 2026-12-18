MOD = 10**9 + 7
N, K = map(int, input().split())
G = [list(map(int, input().split())) for _ in range(N)]


def matmul(A, B):
    C = []
    for i in range(N):
        row = [0] * N
        for k, a in enumerate(A[i]):
            if a:
                row = [r + a * b for r, b in zip(row, B[k])]
        C.append([r % MOD for r in row])
    return C


def vecmul(x, B):
    row = [0] * N
    for k, a in enumerate(x):
        if a:
            row = [r + a * b for r, b in zip(row, B[k])]
    return [r % MOD for r in row]


x = [1] + [0] * (N - 1)
P = G
while K:
    if K & 1:
        x = vecmul(x, P)
    K >>= 1
    if K:
        P = matmul(P, P)
print(*x)
