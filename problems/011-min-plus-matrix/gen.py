import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 5)
M = random.randint(0, 10)
Q = random.randint(1, 5)
W = random.choice([3, 10**9])
print(N, M, Q)
for _ in range(M):
    print(random.randint(1, N), random.randint(1, N), random.randint(-W, W))
for _ in range(Q):
    print(random.randint(1, N), random.randint(1, N), random.randint(1, 40))
