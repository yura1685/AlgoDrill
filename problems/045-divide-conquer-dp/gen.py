import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 14)
K = random.randint(1, N)
C = random.randint(1, N)
print(N, K)
print(*[random.randint(1, C) for _ in range(N)])
