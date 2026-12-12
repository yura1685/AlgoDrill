import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
M = random.choice([3, 30, 10**4])
print(N, random.randint(0, random.choice([5, 1000, 10**12])))
print(*[random.randint(-M, M) for _ in range(N)])
