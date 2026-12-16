from itertools import permutations

N, M = map(int, input().split())
C = [tuple(map(int, input().split())) for _ in range(M)]
for p in permutations(range(1, N + 1)):  # p = (L_1, ..., L_N) を辞書順に
    if all(p[a - 1] < p[b - 1] for a, b in C):
        print(*p)
        break
else:
    print(-1)
