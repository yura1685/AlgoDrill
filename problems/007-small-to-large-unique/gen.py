import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
X = random.choice([1, 2, 3, N, 10**9])
print(N)
print(*[random.randint(1, X) for _ in range(N)])
print(*[random.randint(1, v - 1) for v in range(2, N + 1)])
