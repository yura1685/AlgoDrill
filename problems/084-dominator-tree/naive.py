N, M = map(int, input().split())
g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)


def reach(ban):
    seen = [False] * N
    seen[0] = True
    st = [0]
    while st:
        v = st.pop()
        for w in g[v]:
            if w != ban and not seen[w]:
                seen[w] = True
                st.append(w)
    return seen


base = reach(-1)
ans = []
for u in range(1, N):
    r = reach(u)
    ans.append(sum(1 for v in range(N) if v != u and base[v] and not r[v]))
print(*ans)
