import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
S = random.randint(1, 30)
X = random.choice([3, 10, 30])
print(N, S)
print(*[random.randint(1, X) for _ in range(N)])
