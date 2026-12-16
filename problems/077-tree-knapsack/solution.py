MOD = 998244353
N = int(input())
adj = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)

parent = [-1] * N
order = [0]
seen = [False] * N
seen[0] = True
for v in order:
    for w in adj[v]:
        if not seen[w]:
            seen[w] = True
            parent[w] = v
            order.append(w)

# f[v][s] = v を含み v の部分木に収まる、大きさ s の連結な頂点集合の個数
f = [None] * N
ans = [0] * (N + 1)
for v in reversed(order):
    cur = [0, 1]
    for c in adj[v]:
        if c == parent[v]:
            continue
        fc = f[c]
        new = cur + [0] * (len(fc) - 1)  # c 側を使わない場合はそのまま
        # v 側の大きさ a と c 側の大きさ b をつなげて a + b。短い方でループし、長い方はスライスでまとめて足す
        A, B = (cur, fc) if len(cur) <= len(fc) else (fc, cur)
        for a in range(1, len(A)):
            x = A[a]
            if x:
                seg = new[a + 1:a + len(B)]
                new[a + 1:a + len(B)] = [(s + x * y) % MOD for s, y in zip(seg, B[1:])]
        cur = new
        f[c] = None
    f[v] = cur
    for s in range(1, len(cur)):
        ans[s] = (ans[s] + cur[s]) % MOD
print(*ans[1:])
