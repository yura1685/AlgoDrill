N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]


def connected(edges):
    adj = [[] for _ in range(N + 1)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {1}
    st = [1]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return len(seen) == N


def bridges(edges):
    return sum(1 for i in range(len(edges)) if not connected(edges[:i] + edges[i + 1:]))


print(min(bridges(E + [(a, b)]) for a in range(1, N + 1) for b in range(a + 1, N + 1)))
