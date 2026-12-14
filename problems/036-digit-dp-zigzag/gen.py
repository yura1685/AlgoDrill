import random
import sys

random.seed(int(sys.argv[1]))
R = random.randint(1, random.choice([30, 300, 3000, 30000]))
L = random.randint(1, R)
M = random.choice([1, random.randint(1, 15), random.randint(1, 10**4)])
print(L, R, M)
