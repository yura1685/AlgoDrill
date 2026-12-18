MOD = 998244353
K, N = map(int, input().split())
a = list(map(int, input().split()))
c = list(map(int, input().split()))

if N <= 3000:
    seq = a[:]
    while len(seq) < N:
        seq.append(sum(c[i] * seq[-1 - i] for i in range(K)) % MOD)
    print(seq[N - 1])
else:
    # 行列累乗（コンパニオン行列）
    def matmul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(K)) % MOD for j in range(K)] for i in range(K)]

    M = [[0] * K for _ in range(K)]
    M[0] = c[:]
    for i in range(1, K):
        M[i][i - 1] = 1
    R = [[int(i == j) for j in range(K)] for i in range(K)]
    e = N - K
    while e:
        if e & 1:
            R = matmul(R, M)
        M = matmul(M, M)
        e >>= 1
    # 状態ベクトル (a_K, a_{K-1}, ..., a_1)
    v = a[::-1]
    print(sum(R[0][j] * v[j] for j in range(K)) % MOD)
