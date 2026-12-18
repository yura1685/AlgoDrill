MOD = 998244353
N = int(input())
p = list(map(int, input().split()))

children = [[] for _ in range(N + 1)]  # 頂点 0 を仮想的な根にする
for i in range(1, N + 1):
    children[p[i - 1]].append(i)
order = [0]
for v in order:
    order.extend(children[v])
size = [1] * (N + 1)
for v in reversed(order[1:]):
    size[p[v - 1]] += size[v]

# 答え = N! / (各仕事の部分木の大きさの積)
num = 1
for i in range(2, N + 1):
    num = num * i % MOD
den = 1
for v in range(1, N + 1):
    den = den * size[v] % MOD
print(num * pow(den, MOD - 2, MOD) % MOD)
