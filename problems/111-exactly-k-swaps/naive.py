N, K = map(int, input().split())
now = {tuple(range(1, N + 1))}
for _ in range(K):
    nxt = set()
    for p in now:
        for i in range(N - 1):
            q = list(p)
            q[i], q[i + 1] = q[i + 1], q[i]
            nxt.add(tuple(q))
    now = nxt
print(len(now) % 998244353)
