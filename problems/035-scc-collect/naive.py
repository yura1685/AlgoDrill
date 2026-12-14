# (いる広場, 訪れた広場の集合) の状態を全探索する
N, M = map(int, input().split())
W = list(map(int, input().split()))
g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)
seen = {(0, 1)}
stack = [(0, 1)]
while stack:
    v, S = stack.pop()
    for w in g[v]:
        st = (w, S | 1 << w)
        if st not in seen:
            seen.add(st)
            stack.append(st)
ans = [-1] * N
for v, S in seen:
    ans[v] = max(ans[v], sum(W[i] for i in range(N) if S >> i & 1))
print('\n'.join(map(str, ans)))
