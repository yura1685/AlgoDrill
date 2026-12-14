import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
M = random.randint(1, 20)
X = random.choice([3, 10, 25])
print(N, M)
print(*[random.randint(1, X) for _ in range(N)])
