MOD = 998244353
N = int(input())
a = list(map(int, input().split()))
A = sum(a)

# f[s] = (a の和が s になる部分集合 S についての (-1)^(|S|+1) の和)
f = [0] * (A + 1)
f[0] = MOD - 1  # 空集合
for x in a:
    # 後ろから更新すれば、同じ要素を 2 回使わない
    f[x:] = [(u - v) % MOD for u, v in zip(f[x:], f[:A + 1 - x])]

inv = [0, 1] + [0] * (A - 1)
for s in range(2, A + 1):
    inv[s] = (MOD - (MOD // s) * inv[MOD % s] % MOD) % MOD

# E[max] = sum_{S != 空} (-1)^(|S|+1) E[min_{i in S} T_i],  E[min] = A / a(S)
ans = 0
for s in range(1, A + 1):
    ans += f[s] * inv[s]
print(ans % MOD * A % MOD)
