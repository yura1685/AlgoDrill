N, M, Q = map(int, input().split())
adj = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)
for _ in range(Q):
    a, b = map(int, input().split())
    cnt = 0
    for c in range(1, N + 1):
        if c == a or c == b:
            continue
        seen = {a, c}  # c を通らずに a から行ける町を調べる
        stack = [a]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        if b not in seen:
            cnt += 1
    print(cnt)
