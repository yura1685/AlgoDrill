N = int(input())
C = [list(map(int, input().split())) for _ in range(N)]

INF = float('inf')
# ハンガリアン法（ポテンシャル u, v を持ち、作業者を 1 人ずつ追加する）
u = [0] * (N + 1)  # 作業者側のポテンシャル（1-indexed）
v = [0] * (N + 1)  # 仕事側のポテンシャル（仕事 0 は番兵）
match = [0] * (N + 1)  # match[j] : 仕事 j を担当する作業者（0 なら未割り当て）
way = [0] * (N + 1)
for i in range(1, N + 1):
    match[0] = i
    j0 = 0
    minv = [INF] * (N + 1)
    used = [False] * (N + 1)
    while True:
        used[j0] = True
        i0 = match[j0]
        row = C[i0 - 1]
        ui = u[i0]
        delta = INF
        j1 = 0
        for j in range(1, N + 1):
            if not used[j]:
                cur = row[j - 1] - ui - v[j]
                if cur < minv[j]:
                    minv[j] = cur
                    way[j] = j0
                if minv[j] < delta:
                    delta = minv[j]
                    j1 = j
        for j in range(N + 1):
            if used[j]:
                u[match[j]] += delta
                v[j] -= delta
            else:
                minv[j] -= delta
        j0 = j1
        if match[j0] == 0:
            break
    # 増加路に沿って割り当てを更新
    while j0:
        j1 = way[j0]
        match[j0] = match[j1]
        j0 = j1

print(sum(C[match[j] - 1][j - 1] for j in range(1, N + 1)))
