import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 30)
alpha = random.choice(['a', 'ab', 'abc', 'abcdefghijklmnopqrstuvwxyz'])
print(''.join(random.choice(alpha) for _ in range(N)))
