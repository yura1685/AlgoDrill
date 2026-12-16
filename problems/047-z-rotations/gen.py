import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
if random.random() < 0.3:
    p = random.randint(1, 3)
    base = ''.join(random.choice('ab') for _ in range(p))
    S = (base * N)[:N]
else:
    S = ''.join(random.choice('abc'[:random.randint(1, 3)]) for _ in range(N))
print(len(S))
print(S)
