import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(1, 7)
W = random.randint(1, 7)
N = random.randint(1, 6)
print(H, W, N)
for _ in range(N):
    a, b = sorted(random.randint(1, H) for _ in range(2))
    c, d = sorted(random.randint(1, W) for _ in range(2))
    print(a, b, c, d)
