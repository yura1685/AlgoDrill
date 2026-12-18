import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
perm = list(range(1, N + 1))
random.shuffle(perm)
print(N)
for v in range(1, N):
    print(perm[random.randrange(v)], perm[v])
