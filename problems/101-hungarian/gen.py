import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 7)
X = random.choice([3, 20, 10**9])
print(N)
for _ in range(N):
    print(*[random.randint(0, X) for _ in range(N)])
