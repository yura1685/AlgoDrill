import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
M = random.randint(1, N)
X = sorted(x for x in range(1, N) if random.random() < 0.35)
print(N, M, len(X))
print(*X)
