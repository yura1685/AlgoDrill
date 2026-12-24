import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
K = random.randint(1, N)
D = random.randrange(N) if random.random() < 0.3 else random.randint(0, min(3, N - 1))
print(N, K, D)
