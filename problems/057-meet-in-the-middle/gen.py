import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
X = random.choice([10, 10**15])
items = [(random.randint(1, X), random.randint(1, X)) for _ in range(N)]
W = random.randint(1, sum(w for _, w in items))
print(N, W)
for v, w in items:
    print(v, w)
