from heapq import heapify, heappush, heappop

N = int(input())
INF = 10**18
val = [-INF] + list(map(int, input().split())) + [-INF]  # 両端は番兵
left = [max(0, i - 1) for i in range(N + 2)]   # 左隣の区画
right = [min(N + 1, i + 1) for i in range(N + 2)]  # 右隣の区画
alive = [True] * (N + 2)

heap = [(-val[i], i) for i in range(1, N + 1)]
heapify(heap)
total = 0
ans = []
for k in range((N + 1) // 2):
    while True:
        x, i = heappop(heap)
        if alive[i] and val[i] == -x:
            break
    total += val[i]
    ans.append(total)
    # 両隣 l, r とまとめて、「i をやめて l と r を選ぶ」ことを表す区画に置き換える
    l, r = left[i], right[i]
    val[i] = max(-INF, val[l] + val[r] - val[i])
    if l != 0:
        alive[l] = False
        left[i] = left[l]
        right[left[i]] = i
    if r != N + 1:
        alive[r] = False
        right[i] = right[r]
        left[right[i]] = i
    heappush(heap, (-val[i], i))
print(*ans, sep='\n')
