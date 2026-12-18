import random
import sys

random.seed(int(sys.argv[1]))
MOD = 998244353
K = random.randint(1, 6)
N = random.choice([random.randint(1, 30), random.randint(1, 3000), random.randint(1, 10**18)])
X = random.choice([3, MOD - 1])
print(K, N)
print(*[random.randint(0, X) for _ in range(K)])
print(*[random.choice([random.randint(0, X), MOD - 1]) for _ in range(K)])
