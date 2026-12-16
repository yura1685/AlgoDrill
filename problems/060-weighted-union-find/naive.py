# 受理した報告をすべて持ち、毎回 BFS で差を求める
N, Q = map(int, input().split())
adj = [[] for _ in range(N + 1)]


def pot_from(a):
    p = {a: 0}
    st = [a]
    while st:
        v = st.pop()
        for w, d in adj[v]:
            if w not in p:
                p[w] = p[v] + d
                st.append(w)
    return p


for _ in range(Q):
    q = list(map(int, input().split()))
    a, b = q[1], q[2]
    p = pot_from(a)
    if q[0] == 1:
        d = q[3]
        if b in p and p[b] != d:
            print('No')
        else:
            adj[a].append((b, d))
            adj[b].append((a, -d))
            print('Yes')
    else:
        print(p[b] if b in p else '?')
