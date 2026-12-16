N = int(input())
adj = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))
    adj[v].append((u, w))
for s in range(1, N + 1):
    d = {s: 0}
    st = [s]
    while st:
        v = st.pop()
        for w, c in adj[v]:
            if w not in d:
                d[w] = d[v] + c
                st.append(w)
    print(max(d.values()))
