N = int(input())
C = list(map(int, input().split()))
P = [0, 0] + list(map(int, input().split()))  # P[v]: 頂点 v の親（頂点 1 は根）

children = [[] for _ in range(N + 1)]
for v in range(2, N + 1):
    children[P[v]].append(v)

# BFS 順を作り、逆順に処理すれば子が親より先に処理される
order = [1]
for v in order:
    order.extend(children[v])

cnt = [None] * (N + 1)   # cnt[v]: 部分木 v の 色 -> 出現回数
ones = [0] * (N + 1)     # ones[v]: 出現回数がちょうど 1 の色の数
ans = [0] * (N + 1)
for v in reversed(order):
    big = {C[v - 1]: 1}
    one = 1
    for u in children[v]:
        small, so = cnt[u], ones[u]
        cnt[u] = None
        if len(small) > len(big):
            big, small, one, so = small, big, so, one
        # 小さい方を大きい方へ 1 要素ずつ移す
        for c, k in small.items():
            old = big.get(c, 0)
            new = old + k
            big[c] = new
            if old == 1:
                one -= 1
            if new == 1:
                one += 1
    cnt[v] = big
    ones[v] = one
    ans[v] = one
print('\n'.join(map(str, ans[1:])))
