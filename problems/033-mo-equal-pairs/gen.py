import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 30)
Q = random.randint(1, 30)
C = random.randint(1, N)
print(N, Q)
print(*[random.randint(1, C) for _ in range(N)])
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    print(l, r)
