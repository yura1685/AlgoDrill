from itertools import permutations

N = int(input())
D = [tuple(map(int, input().split())) for _ in range(N)]
best = None
for p in set(permutations(D)):
    if all(p[i][1] == p[i + 1][0] for i in range(N - 1)):
        seq = [p[0][0]] + [b for _, b in p]
        if best is None or seq < best:
            best = seq
print(*best if best else [-1])
