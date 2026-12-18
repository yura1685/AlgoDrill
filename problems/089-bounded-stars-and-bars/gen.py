import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
S = random.randint(0, 40)
L = random.choice([0, 0, random.randint(0, 5)])
R = random.choice([L + random.randint(0, 6), random.randint(L, 10**9)])
print(N, S, L, R)
