import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
X = random.choice([2, 4, 10, 10**9])
print(N)
for _ in range(N):
    print(random.randint(0, X), random.randint(0, X))
