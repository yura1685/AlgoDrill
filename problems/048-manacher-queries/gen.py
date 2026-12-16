import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
Q = random.randint(1, 20)
S = ''.join(random.choice('ab' if random.random() < 0.7 else 'abc') for _ in range(N))
print(N, Q)
print(S)
for _ in range(Q):
    l = random.randint(1, N)
    print(l, random.randint(l, N))
