import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 20)
X = random.choice([2, 4, 10, 200000])
print(N)
print(*(random.randint(1, X) for _ in range(N)))
