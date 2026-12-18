import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 3)
print(N)
print(*[random.randint(1, random.choice([12, 40, 64])) for _ in range(N)])
