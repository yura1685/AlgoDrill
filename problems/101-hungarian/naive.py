from itertools import permutations

N = int(input())
C = [list(map(int, input().split())) for _ in range(N)]
print(min(sum(C[i][p[i]] for i in range(N)) for p in permutations(range(N))))
