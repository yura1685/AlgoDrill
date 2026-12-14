import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
S = ''.join(random.choice('abc'[:random.randint(1, 3)]) for _ in range(N))
K = random.randint(1, N * (N + 1) // 2 + 2)
print(N, K)
print(S)
