N, D, M = map(int, input().split())

# 変数 x (0 <= x < V) のリテラル: 2x が「x が真」、2x+1 が「x が偽」
# 旅行者 i の変数 i が真 = 2 番目の候補日を選ぶ
V = N
days = [[] for _ in range(D)]
for i in range(N):
    a, b = map(int, input().split())
    days[a - 1].append(2 * i + 1)  # 1 番目の候補 a を選ぶ = 変数 i が偽
    days[b - 1].append(2 * i)      # 2 番目の候補 b を選ぶ = 変数 i が真

src = []
dst = []


def imply(p, q):
    """p ならば q（対偶 ¬q ならば ¬p も追加）"""
    src.append(p)
    dst.append(q)
    src.append(q ^ 1)
    dst.append(p ^ 1)


# 各日について「高々 1 つ」を接頭辞変数で O(k) 本の節に落とす
for lits in days:
    if len(lits) <= 1:
        continue
    prev = -1
    for lit in lits:
        cur = 2 * V  # 接頭辞変数 P_j = (L_1 or ... or L_j)
        V += 1
        imply(lit, cur)
        if prev != -1:
            imply(prev, cur)
            imply(prev, lit ^ 1)
        prev = cur

for _ in range(M):
    x, p, y, q = map(int, input().split())
    lx = 2 * (x - 1) + (1 if p == 1 else 0)
    ly = 2 * (y - 1) + (1 if q == 1 else 0)
    # not (lx and ly)  <=>  lx ならば not ly
    imply(lx, ly ^ 1)

# 隣接リストを CSR 形式で持つ
n = 2 * V
start = [0] * (n + 1)
for s in src:
    start[s + 1] += 1
for i in range(n):
    start[i + 1] += start[i]
adj = [0] * len(src)
pos = start[:]
for s, t in zip(src, dst):
    adj[pos[s]] = t
    pos[s] += 1

# Tarjan の強連結成分分解（非再帰）
index = [-1] * n
low = [0] * n
comp = [-1] * n
onstack = [False] * n
stack = []
it = [0] * n
counter = 0
ncomp = 0
for root in range(n):
    if index[root] != -1:
        continue
    call = [root]
    index[root] = low[root] = counter
    counter += 1
    stack.append(root)
    onstack[root] = True
    it[root] = start[root]
    while call:
        v = call[-1]
        e = it[v]
        if e < start[v + 1]:
            it[v] = e + 1
            w = adj[e]
            if index[w] == -1:
                index[w] = low[w] = counter
                counter += 1
                stack.append(w)
                onstack[w] = True
                it[w] = start[w]
                call.append(w)
            elif onstack[w] and index[w] < low[v]:
                low[v] = index[w]
        else:
            call.pop()
            if call and low[v] < low[call[-1]]:
                low[call[-1]] = low[v]
            if low[v] == index[v]:
                while True:
                    w = stack.pop()
                    onstack[w] = False
                    comp[w] = ncomp
                    if w == v:
                        break
                ncomp += 1

print('No' if any(comp[2 * x] == comp[2 * x + 1] for x in range(V)) else 'Yes')
