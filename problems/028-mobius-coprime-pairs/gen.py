import random
import sys

random.seed(int(sys.argv[1]))
Q = random.randint(1, 5)
print(Q)
for _ in range(Q):
    n = random.randint(1, 60)
    m = random.randint(1, 60)
    k = random.randint(1, random.choice([3, 60]))
    print(n, m, k)
