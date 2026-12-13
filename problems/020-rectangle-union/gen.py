import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
X = random.choice([5, 20, 10**9])
print(N)
for _ in range(N):
    x1, x2 = sorted(random.sample(range(0, X + 1), 2))
    y1, y2 = sorted(random.sample(range(0, X + 1), 2))
    print(x1, y1, x2, y2)
