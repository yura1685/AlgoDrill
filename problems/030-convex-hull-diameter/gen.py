import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, random.choice([15, 60]))
X = random.choice([2, 5, 30, 10**9])
mode = random.random()
print(N)
for _ in range(N):
    if mode < 0.2:
        t = random.randint(-X, X)
        print(t, 2 * t)  # 一直線上
    else:
        print(random.randint(-X, X), random.randint(-X, X))
