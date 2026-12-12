import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
M = random.choice([3, 10, 10**9])
print(N)
print(*[random.randint(-M, M) for _ in range(N)])
print(*[random.randint(1, random.choice([1, 5, 10**9])) for _ in range(N)])
