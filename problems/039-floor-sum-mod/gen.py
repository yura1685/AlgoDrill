import random
import sys

random.seed(int(sys.argv[1]))
T = random.randint(1, 10)
print(T)
for _ in range(T):
    X = random.choice([5, 50, 10**9])
    print(random.randint(1, 300), random.randint(1, X), random.randint(0, X), random.randint(0, X))
