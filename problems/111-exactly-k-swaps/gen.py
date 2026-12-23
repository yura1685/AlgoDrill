import random
import sys

random.seed(int(sys.argv[1]))
print(random.randint(2, 6), random.randint(0, 18))
