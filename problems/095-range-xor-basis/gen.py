import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
Q = random.randint(1, 15)
X = random.choice([4, 16, 1 << 20])
print(N, Q)
print(*[random.randrange(X) for _ in range(N)])
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    print(l, r)
