import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 6)
M = random.randint(1, 8)
K = random.randint(1, 10)
print(N, M, K)
print(*[random.randint(1, N) for _ in range(M)])
print(*[random.randint(1, 40) for _ in range(N)])
for _ in range(K):
    l = random.randint(1, M)
    print(l, random.randint(l, M), random.randint(1, 5))
