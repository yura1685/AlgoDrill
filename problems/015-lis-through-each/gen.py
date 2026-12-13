import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 13)
X = random.choice([2, 4, N + 1, 10**9])
print(N)
print(*(random.randint(1, X) for _ in range(N)))
