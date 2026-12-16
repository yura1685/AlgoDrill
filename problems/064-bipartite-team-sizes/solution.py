from collections import deque, Counter

N, M = map(int, input().split())
adj = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

# 二部グラフ判定と、各成分の両側の大きさ
color = [-1] * (N + 1)
base = 0
cnt = Counter()
ok = True
for s in range(1, N + 1):
    if color[s] != -1:
        continue
    color[s] = 0
    size = [1, 0]
    q = deque([s])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if color[w] == -1:
                color[w] = color[v] ^ 1
                size[color[w]] += 1
                q.append(w)
            elif color[w] == color[v]:
                ok = False
    base += min(size)
    cnt[abs(size[0] - size[1])] += 1

if not ok:
    print('0' * (N + 1))
else:
    bits = 1  # bits の第 s ビット = 差の和 s が作れる
    for d, c in cnt.items():
        if d == 0:
            continue
        k = 1
        while c > 0:  # 二進分解: 1, 2, 4, ..., 余り
            t = min(k, c)
            bits |= bits << (d * t)
            c -= t
            k *= 2
    bits <<= base
    s = bin(bits)[2:][::-1]
    print((s + '0' * (N + 1))[:N + 1])
