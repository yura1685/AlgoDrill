import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(1, 6)
W = random.randint(1, 6)
X = random.choice([3, 10**9])
lo = random.choice([-X, 0])
print(H, W)
for _ in range(H):
    print(*(random.randint(lo, X) for _ in range(W)))
