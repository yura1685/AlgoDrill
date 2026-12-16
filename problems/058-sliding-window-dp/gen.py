import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
K = random.randint(1, N)
X = random.choice([5, 10**9])
print(N, K)
print(*[random.randint(1, X) for _ in range(N)])
