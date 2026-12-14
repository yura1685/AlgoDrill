import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
K = random.randint(1, N)
X = random.choice([5, 100, 10**6])
print(N, K)
for _ in range(N):
    print(random.randint(0, X), random.randint(1, X))
