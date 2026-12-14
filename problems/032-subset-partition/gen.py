import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
X = random.choice([3, 10**9])
C = [[0] * N for _ in range(N)]
for i in range(N):
    for j in range(i + 1, N):
        C[i][j] = C[j][i] = random.randint(-X, X)
print(N)
for row in C:
    print(*row)
