import random
import sys

random.seed(int(sys.argv[1]))
K = random.choice([1, 2, 3, 4, 5, 20])
X = random.choice([4, 8, 16, 1 << 18]) if K <= 5 else 16
M = random.randint(1, min(6, X - 1))
print(K, M)
print(*random.sample(range(1, X), M))
