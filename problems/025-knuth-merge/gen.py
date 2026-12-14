import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 30)
X = random.choice([1, 5, 10**9])
print(N)
print(*(random.randint(1, X) for _ in range(N)))
