import random
import sys

random.seed(int(sys.argv[1]))
X = random.choice([10, 1000, 100000])
print(random.randint(1, X), random.randint(1, X))
