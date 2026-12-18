import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 30)
C = random.randint(1, 4)
print(N)
print(*[random.choice([1, 2, 3, 10**9][:C]) for _ in range(N)])
