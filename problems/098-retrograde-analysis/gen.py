import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
M = random.randint(0, 2 * N)
print(N, M)
for _ in range(M):
    print(random.randint(1, N), random.randint(1, N))
