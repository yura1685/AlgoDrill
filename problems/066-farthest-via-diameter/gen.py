import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 12)
X = random.choice([1, 5, 10**9])
perm = list(range(1, N + 1))
random.shuffle(perm)
print(N)
for v in range(1, N):
    print(perm[random.randrange(v)], perm[v], random.randint(1, X))
