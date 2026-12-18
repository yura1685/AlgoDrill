import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
print(N)
print(*[random.randint(1, random.choice([1, 3, 10])) for _ in range(N)])
