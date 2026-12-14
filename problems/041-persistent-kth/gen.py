import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 20)
Q = random.randint(1, 20)
X = random.choice([3, 10, 10**9])
print(N, Q)
print(*[random.randint(-X, X) for _ in range(N)])
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    print(l, r, random.randint(1, r - l + 1))
