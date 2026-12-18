MOD = 998244353
K, N = map(int, input().split())
a = list(map(int, input().split()))
c = list(map(int, input().split()))


def mul(f, g):
    # 多項式の積（係数は MOD で割った余り）
    res = [0] * (len(f) + len(g) - 1)
    lg = len(g)
    for i, x in enumerate(f):
        if x:
            res[i:i + lg] = [r + x * y for r, y in zip(res[i:i + lg], g)]
    return [v % MOD for v in res]


if N <= K:
    print(a[N - 1])
else:
    # 母関数 A(x) = a_1 + a_2 x + a_3 x^2 + ... = P(x) / Q(x)
    Q = [1] + [(-x) % MOD for x in c]
    P = mul(a, Q)[:K]
    n = N - 1  # 求めたいのは x^n の係数
    while n:
        Qm = [x if i % 2 == 0 else (-x) % MOD for i, x in enumerate(Q)]  # Q(-x)
        U = mul(P, Qm)
        V = mul(Q, Qm)  # 偶関数
        P = U[n % 2::2]
        Q = V[::2]
        n //= 2
    # Q の定数項は常に 1
    print(P[0] % MOD)
