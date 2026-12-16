import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
Q = random.randint(1, 10)
perm = list(range(1, N + 1))
random.shuffle(perm)
print(N, Q)
for v in range(1, N):
    print(perm[random.randrange(v)], perm[v])
for _ in range(Q):
    print(random.randint(1, N), random.randint(1, N))
