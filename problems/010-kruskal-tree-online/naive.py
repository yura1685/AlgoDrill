N, M, Q = map(int, input().split())
X = list(map(int, input().split()))
E = [tuple(map(int, input().split())) for _ in range(M)]
last = 0
for _ in range(Q):
    a, b = map(int, input().split())
    v = (a + last) % N
    lim = (b + last) % 10**9 + 1
    G = [[] for _ in range(N)]
    for x, y, w in E:
        if w <= lim:
            G[x - 1].append(y - 1)
            G[y - 1].append(x - 1)
    seen = {v}
    st = [v]
    while st:
        x = st.pop()
        for y in G[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    last = sum(X[x] for x in seen)
    print(last)
