N = int(input())
P = [p - 1 for p in map(int, input().split())]  # 根は -1

# g(v) = XOR_{c: 子} (g(c) + 1)、p_i < i なので番号の大きい方から
g = [0] * N
for v in range(N - 1, -1, -1):
    if P[v] >= 0:
        g[P[v]] ^= g[v] + 1

G = 0
for v in range(N):
    if P[v] < 0:
        G ^= g[v]

# need(v): v の部分木の中で枝を切って g(v) をこの値にできれば勝ち（-1 は不可能）
need = [-1] * N
ans = 0
for v in range(N):
    p = P[v]
    if p < 0:
        need[v] = G ^ g[v]
        continue
    if need[p] < 0:
        continue
    # 枝 (p, v) を切る手
    if g[p] ^ (g[v] + 1) == need[p]:
        ans += 1
    h = need[p] ^ g[p] ^ (g[v] + 1)
    if h >= 1:
        need[v] = h - 1
print(ans)
