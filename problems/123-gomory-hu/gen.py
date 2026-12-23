import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
M = random.randint(1, 14)
Q = random.randint(1, 10)
C = random.choice([1, 5, 20])
print(N, M, Q)
for _ in range(M):
    print(*random.sample(range(1, N + 1), 2), random.randint(1, C))
for _ in range(Q):
    print(*random.sample(range(1, N + 1), 2))
