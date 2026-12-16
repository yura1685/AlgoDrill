N = int(input())
D = [tuple(map(int, input().split())) for _ in range(N)]
V = max(max(a, b) for a, b in D) + 1
adj = [[] for _ in range(V)]
deg = [0] * V  # 出次数 - 入次数
for a, b in D:
    adj[a].append(b)
    deg[a] += 1
    deg[b] -= 1

starts = [v for v in range(V) if deg[v] == 1]
bad = [v for v in range(V) if deg[v] not in (-1, 0, 1)]
if bad or len(starts) > 1:
    print(-1)
else:
    s = starts[0] if starts else min(a for a, _ in D)
    for v in range(V):
        adj[v].sort(reverse=True)  # 末尾から取り出すと小さい順
    # Hierholzer のアルゴリズム（非再帰）
    stack = [s]
    path = []
    while stack:
        v = stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            path.append(stack.pop())
    if len(path) != N + 1:  # 使われなかった札がある（つながっていない）
        print(-1)
    else:
        print(*path[::-1])
