import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 6)
M = random.randint(1, 10)
K = random.randint(1, 6)
W = random.choice([1, 3, 8])
print(N, M, K)
for _ in range(M):
    print(random.randint(1, N), random.randint(1, N), random.randint(1, W))
