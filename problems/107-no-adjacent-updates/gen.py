import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
Q = random.randint(1, 8)
lo = random.choice([-10, -3, 1])
print(N, Q)
print(*[random.randint(lo, 10) for _ in range(N)])
for _ in range(Q):
    print(random.randint(1, N), random.randint(lo, 10))
