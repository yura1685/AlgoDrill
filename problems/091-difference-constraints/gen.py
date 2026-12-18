import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 4)
M = random.randint(1, 6)
print(N, M)
for _ in range(M):
    u = random.randint(1, N)
    v = random.randint(1, N)
    if random.random() < 0.8:
        while v == u:
            v = random.randint(1, N)
    print(u, v, random.randint(-2, 2))
