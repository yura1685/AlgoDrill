import random
import sys

random.seed(int(sys.argv[1]))
p = random.choice([2, 3, 5, 7, 11, 13, 97])
T = random.randint(1, 5)
print(p, T)
for _ in range(T):
    N = random.randint(0, 300)
    print(N, random.randint(0, N + 3))
