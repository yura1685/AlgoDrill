import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
B = random.choice([1, 2, 3, 20])
print(N)
print(*[random.randrange(1 << B) for _ in range(N)])
