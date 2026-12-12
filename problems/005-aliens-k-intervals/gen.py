import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
K = random.randint(1, N)
M = random.choice([2, 10, 10**9])
print(N, K)
print(*[random.randint(-M, M) for _ in range(N)])
