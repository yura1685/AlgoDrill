from collections import deque

T = input()
N = int(input())
ch = [{}]  # トライ木の子
ends = []
for _ in range(N):
    v = 0
    for c in input():
        nx = ch[v].get(c)
        if nx is None:
            nx = len(ch)
            ch[v][c] = nx
            ch.append({})
        v = nx
    ends.append(v)

# 失敗リンクを BFS 順に求める
K = len(ch)
fail = [0] * K
order = []
q = deque([0])
while q:
    v = q.popleft()
    order.append(v)
    for c, u in ch[v].items():
        if v:
            f = fail[v]
            while f and c not in ch[f]:
                f = fail[f]
            fail[u] = ch[f].get(c, 0)
        q.append(u)

# 文章をたどり、各位置での現在のノードを数える
cnt = [0] * K
v = 0
for c in T:
    while v and c not in ch[v]:
        v = fail[v]
    v = ch[v].get(c, 0)
    cnt[v] += 1

# 失敗木で部分木の和をとる（BFS の逆順）
for v in reversed(order):
    if v:
        cnt[fail[v]] += cnt[v]
print('\n'.join(str(cnt[e]) for e in ends))
