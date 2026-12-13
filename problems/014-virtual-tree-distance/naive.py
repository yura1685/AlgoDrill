N = int(input())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    G[u - 1].append((v - 1, w))
    G[v - 1].append((u - 1, w))


def bfs(s):
    d = [-1] * N
    d[s] = 0
    st = [s]
    while st:
        v = st.pop()
        for w, c in G[v]:
            if d[w] < 0:
                d[w] = d[v] + c
                st.append(w)
    return d


D = [bfs(s) for s in range(N)]
Q = int(input())
for _ in range(Q):
    k, *vs = map(int, input().split())
    print(sum(D[vs[i] - 1][vs[j] - 1] for i in range(k) for j in range(i + 1, k)))
