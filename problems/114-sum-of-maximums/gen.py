import random
import sys

random.seed(int(sys.argv[1]))
if random.random() < 0.5:
    print(random.randint(1, 5), random.randint(1, 5))
else:
    print(random.randint(1, 300), random.randint(1, 40))
