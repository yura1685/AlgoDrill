N = int(input())
P = list(map(int, input().split()))
W = [0] + list(map(int, input().split()))
children = [[] for _ in range(N + 1)]
for i in range(2, N + 1):
    children[P[i - 2]].append(i)

order = [1]  # 親が子より先に来る順番
for v in order:
    order += children[v]

# height[v] : v から最も深い部下までの人数、long[v] : 高さが最大の子（いなければ 0）
height = [1] * (N + 1)
height[0] = 0
long = [0] * (N + 1)
for v in reversed(order):
    for c in children[v]:
        if height[c] > height[long[v]]:
            long[v] = c
    height[v] = height[long[v]] + 1

# パスごとに連続した場所を割り当てる。S(v, d) は arr[pos[v] + d] に入る
pos = [0] * (N + 1)
used = height[1]
for v in order:
    for c in children[v]:
        if c == long[v]:
            pos[c] = pos[v] + 1
        else:
            pos[c] = used
            used += height[c]

arr = [0] * N
ans = [0] * (N + 1)
for v in reversed(order):
    p = pos[v]
    arr[p] = W[v]
    best = p  # 最大の位置
    if long[v]:
        b = pos[long[v]] + ans[long[v]]
        if arr[b] > arr[p]:
            best = b
    for c in children[v]:
        if c == long[v]:
            continue
        q = pos[c]
        for d in range(height[c]):
            i = p + 1 + d
            arr[i] += arr[q + d]
            # 値が変わった位置だけを比べればよい
            if arr[i] > arr[best] or (arr[i] == arr[best] and i < best):
                best = i
    ans[v] = best - p
print(*ans[1:], sep='\n')
