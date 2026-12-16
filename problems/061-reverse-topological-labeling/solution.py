import heapq

N, M = map(int, input().split())
rev = [[] for _ in range(N + 1)]  # b -> a（a は b より小さい背番号）
outdeg = [0] * (N + 1)
for _ in range(M):
    a, b = map(int, input().split())
    rev[b].append(a)
    outdeg[a] += 1

# 出次数 0（自分より大きい背番号が必要な選手がいない）の選手のうち、番号最大の選手に大きい背番号から割り当てる
heap = [-v for v in range(1, N + 1) if outdeg[v] == 0]
heapq.heapify(heap)
L = [0] * (N + 1)
label = N
while heap:
    v = -heapq.heappop(heap)
    L[v] = label
    label -= 1
    for u in rev[v]:
        outdeg[u] -= 1
        if outdeg[u] == 0:
            heapq.heappush(heap, -u)
if label > 0:
    print(-1)
else:
    print(*L[1:])
