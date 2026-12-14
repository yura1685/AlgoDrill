import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
P = [0]
for i in range(2, N + 1):
    P.append(0 if random.random() < 0.2 else random.randint(1, i - 1))
print(N)
print(*P)
