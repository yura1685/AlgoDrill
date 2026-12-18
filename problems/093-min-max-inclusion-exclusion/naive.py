MOD = 998244353
N = int(input())
a = list(map(int, input().split()))
A = sum(a)
full = (1 << N) - 1
# E[mask] = 集めた種類が mask のときの、残りの回数の期待値
E = [0] * (1 << N)
for mask in range(full - 1, -1, -1):
    q = sum(a[i] for i in range(N) if not mask >> i & 1)  # 新しい種類が出る重み
    # E = 1 + (A - q)/A * E + sum a_i/A * E[mask | i]  を解く
    s = A
    for i in range(N):
        if not mask >> i & 1:
            s += a[i] * E[mask | 1 << i]
    E[mask] = s % MOD * pow(q, MOD - 2, MOD) % MOD
print(E[0])
