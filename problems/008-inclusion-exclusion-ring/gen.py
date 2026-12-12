import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 8)
M = random.randint(1, 5)
while M ** N > 200000:
    M -= 1
print(N, M)
