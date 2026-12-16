import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
M = random.randint(1, 10)
K = random.randint(0, 3)
print(N, M, K)
for _ in range(M):
    u, v = random.sample(range(1, N + 1), 2)
    print(u, v, 2 * random.randint(1, random.choice([5, 10**8])))
