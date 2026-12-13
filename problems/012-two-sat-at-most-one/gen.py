import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
D = random.randint(2, max(2, N + random.randint(-1, 3)))
M = random.randint(0, random.choice([0, 3, 8])) if N >= 2 else 0
print(N, D, M)
for _ in range(N):
    a, b = random.sample(range(1, D + 1), 2)
    print(a, b)
for _ in range(M):
    x, y = random.sample(range(1, N + 1), 2)
    print(x, random.randint(1, 2), y, random.randint(1, 2))
