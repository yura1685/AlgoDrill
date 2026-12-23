import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
lo, hi = random.choice([(1, 5), (1, 20), (-10, 10), (-5, -1)])
print(N)
print(*[random.randint(lo, hi) for _ in range(N)])
