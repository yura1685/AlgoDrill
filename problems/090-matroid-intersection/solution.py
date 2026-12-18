N, M = map(int, input().split())
A, B, C = [], [], []
for _ in range(M):
    a, b, c = map(int, input().split())
    A.append(a - 1)
    B.append(b - 1)
    C.append(c)

chosen = [False] * M

# 最初に貪欲に選べるだけ選んでおく（増加路を探す回数を減らすため）
uf = list(range(N))


def find(x):
    while uf[x] != x:
        uf[x] = uf[uf[x]]
        x = uf[x]
    return x


used_color = set()
for j in range(M):
    ra, rb = find(A[j]), find(B[j])
    if ra != rb and C[j] not in used_color:
        uf[ra] = rb
        used_color.add(C[j])
        chosen[j] = True

while True:
    # 選んだ辺の森を根付き木にする
    adj = [[] for _ in range(N)]
    for j in range(M):
        if chosen[j]:
            adj[A[j]].append((B[j], j))
            adj[B[j]].append((A[j], j))
    comp = [-1] * N
    depth = [0] * N
    up_v = [-1] * N  # 親の頂点
    up_e = [-1] * N  # 親へ向かう辺の番号
    for s in range(N):
        if comp[s] != -1:
            continue
        comp[s] = s
        st = [s]
        while st:
            v = st.pop()
            for w, j in adj[v]:
                if comp[w] == -1:
                    comp[w] = s
                    depth[w] = depth[v] + 1
                    up_v[w] = v
                    up_e[w] = j
                    st.append(w)
    owner = {}  # 色 -> その色の選んだ辺
    for j in range(M):
        if chosen[j]:
            owner[C[j]] = j

    # 交換グラフ
    #   選んだ辺 y -> 選んでいない辺 x : 森から y を除いて x を加えても森（x の閉路上に y がある）
    #   選んでいない辺 x -> 選んだ辺 y : y を除いて x を加えても色が重複しない（同じ色）
    rev = [[] for _ in range(M)]
    sources = []
    for x in range(M):
        if chosen[x]:
            continue
        u, v = A[x], B[x]
        if comp[u] != comp[v]:
            sources.append(x)  # そのまま加えても森のまま
            continue
        while u != v:  # x を加えたときにできる閉路を森の上でたどる
            if depth[u] < depth[v]:
                u, v = v, u
            rev[up_e[u]].append(x)
            u = up_v[u]

    prev = [-2] * M
    for x in sources:
        prev[x] = -1
    queue = sources[:]
    goal = -1
    for e in queue:
        if not chosen[e]:
            if C[e] not in owner:  # そのまま加えても色が重複しない
                goal = e
                break
            nxt = [owner[C[e]]]
        else:
            nxt = rev[e]
        for f in nxt:
            if prev[f] == -2:
                prev[f] = e
                queue.append(f)
    if goal == -1:
        break
    e = goal
    while e != -1:
        chosen[e] = not chosen[e]
        e = prev[e]

print(sum(chosen))
