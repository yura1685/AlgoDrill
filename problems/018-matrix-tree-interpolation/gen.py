import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 6)
M = random.randint(0, 12) if N >= 2 else 0
print(N, M)
for _ in range(M):
    u, v = random.sample(range(1, N + 1), 2)
    print(u, v, random.randint(1, 2))
