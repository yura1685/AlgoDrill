import random
import sys

random.seed(int(sys.argv[1]))
while True:
    N = random.randint(1, 12)
    K = random.randint(1, 5)
    if K ** N <= 20000:
        break
print(N, K)
