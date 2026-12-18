# 列そのものを状態にした BFS
from collections import deque

N = int(input())
A = tuple(map(int, input().split()))
B = tuple(map(int, input().split()))
dist = {A: 0}
q = deque([A])
ans = -1
while q:
    s = q.popleft()
    if s == B:
        ans = dist[s]
        break
    for i in range(N - 1):
        t = list(s)
        t[i], t[i + 1] = t[i + 1], t[i]
        t = tuple(t)
        if t not in dist:
            dist[t] = dist[s] + 1
            q.append(t)
print(ans)
