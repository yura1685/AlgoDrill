import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
X = sorted(random.sample(range(0, random.choice([20, 100, 10**6])), N))
C = random.choice([0, random.randint(0, 50), random.randint(0, 10**12)])
print(N, C)
print(*X)
