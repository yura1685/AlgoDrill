N = int(input())
adj = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))
    adj[v].append((u, w))


def dists(s):
    d = [-1] * (N + 1)
    d[s] = 0
    st = [s]
    while st:
        v = st.pop()
        for w, c in adj[v]:
            if d[w] == -1:
                d[w] = d[v] + c
                st.append(w)
    return d


d1 = dists(1)
a = max(range(1, N + 1), key=d1.__getitem__)
da = dists(a)
b = max(range(1, N + 1), key=da.__getitem__)
db = dists(b)
print('\n'.join(str(max(da[v], db[v])) for v in range(1, N + 1)))
