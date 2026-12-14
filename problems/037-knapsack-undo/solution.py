MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split()))

# F(x) = Π (1 + x^{A_k}) の M 次までの係数
f = [0] * (M + 1)
f[0] = 1
for a in A:
    if a > M:
        continue
    # 大きい方から更新すれば 0/1 ナップサック（スライスでまとめて）
    f[a:] = [(x + y) % MOD for x, y in zip(f[a:], f[:M + 1 - a])]

memo = {}
out = []
for a in A:
    if a not in memo:
        if a > M:
            memo[a] = f[M]
        else:
            # g = F / (1 + x^a): g[j] = f[j] - g[j - a]
            g = f[:a]
            for s in range(a, M + 1, a):
                g.extend([(x - y) % MOD for x, y in zip(f[s:s + a], g[s - a:s])])
            memo[a] = g[M]
    out.append(memo[a])
print('\n'.join(map(str, out)))
