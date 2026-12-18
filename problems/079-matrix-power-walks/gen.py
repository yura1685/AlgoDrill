import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 5)
K = random.randint(1, random.choice([5, 60, 500]))
p = random.random()
print(N, K)
for _ in range(N):
    print(*[1 if random.random() < p else 0 for _ in range(N)])
