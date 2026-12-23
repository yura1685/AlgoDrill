from itertools import permutations

N = int(input())
P = [list(map(int, input().split())) for _ in range(N)]
R = [list(map(int, input().split())) for _ in range(N)]
can = [set() for _ in range(N)]
for perm in permutations(range(1, N + 1)):  # 学生 i の配属先が perm[i]
    owner = [0] * (N + 1)
    for i in range(N):
        owner[perm[i]] = i + 1
    stable = True
    for i in range(N):
        for j in range(1, N + 1):
            if P[i].index(j) < P[i].index(perm[i]) and R[j - 1].index(i + 1) < R[j - 1].index(owner[j]):
                stable = False
    if stable:
        for i in range(N):
            can[i].add(perm[i])
for i in range(N):
    order = [j for j in P[i] if j in can[i]]
    print(order[0], order[-1])
