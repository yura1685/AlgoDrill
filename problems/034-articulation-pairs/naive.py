N, M = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)
for x in range(N):
    comp = [-1] * N
    k = 0
    for s in range(N):
        if s == x or comp[s] != -1:
            continue
        comp[s] = k
        st = [s]
        while st:
            v = st.pop()
            for w in adj[v]:
                if w != x and comp[w] == -1:
                    comp[w] = k
                    st.append(w)
        k += 1
    print(sum(1 for a in range(N) for b in range(a + 1, N)
              if a != x and b != x and comp[a] != comp[b]))
