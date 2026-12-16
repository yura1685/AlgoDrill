N, Q = map(int, input().split())
adj = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)
cnt = [0] * (N + 1)
for _ in range(Q):
    u, v = map(int, input().split())
    par = {u: 0}
    st = [u]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in par:
                par[y] = x
                st.append(y)
    x = v
    while x:
        cnt[x] += 1
        x = par[x]
print(*cnt[1:])
