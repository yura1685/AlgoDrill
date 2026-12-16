import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 30)
X = random.choice([1, 7, 100, 10**8])
print(N)
print(*[random.randint(0, X) for _ in range(N)])
