import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 20)
X = random.choice([2, 3, 6, 10**9])
print(N)
for _ in range(N):
    print(random.randint(1, X), random.randint(1, X), random.randint(1, X))
