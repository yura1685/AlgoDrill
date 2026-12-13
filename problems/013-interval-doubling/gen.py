import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
Q = random.randint(1, 8)
X = random.choice([10, 30, 10**9])
print(N, Q)
for _ in range(N):
    l = random.randint(1, X - 1)
    r = random.randint(l + 1, min(X, l + random.choice([3, X])))
    print(l, r)
for _ in range(Q):
    L = random.randint(1, X - 1)
    R = random.randint(L + 1, X)
    print(L, R)
