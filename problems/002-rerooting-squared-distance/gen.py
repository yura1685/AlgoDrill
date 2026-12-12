import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
print(N)
print(*[random.randint(1, random.choice([3, 10**9])) for _ in range(N)])
for i in range(2, N + 1):
    print(random.randint(1, i - 1), i, random.randint(1, random.choice([3, 10**9])))
