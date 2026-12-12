import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
M = random.randint(0, 12) if N > 1 else 0
K = random.randint(0, 6) if N > 1 else 0
X = random.choice([5, 10**9])
print(N, M, K)
print(*[random.randint(-X, X) for _ in range(N)])
print(*[random.randint(-X, X) for _ in range(N)])
for _ in range(M):
    x, y = random.sample(range(1, N + 1), 2)
    print(x, y, random.randint(1, X))
for _ in range(K):
    x, y = random.sample(range(1, N + 1), 2)
    print(x, y)
