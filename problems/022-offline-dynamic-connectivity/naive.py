N, Q = map(int, input().split())
E = set()
for _ in range(Q):
    c, u, v = map(int, input().split())
    if u > v:
        u, v = v, u
    if c == 1:
        E.add((u, v))
    elif c == 2:
        E.remove((u, v))
    else:
        G = [[] for _ in range(N + 1)]
        for a, b in E:
            G[a].append(b)
            G[b].append(a)
        seen = {u}
        st = [u]
        while st:
            x = st.pop()
            for y in G[x]:
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        print('Yes' if v in seen else 'No')
