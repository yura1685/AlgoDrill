import random
import sys

random.seed(int(sys.argv[1]))
A = 'ab' if random.random() < 0.6 else 'abc'
T = ''.join(random.choice(A) for _ in range(random.randint(1, 30)))
N = random.randint(1, 8)
print(T)
print(N)
for _ in range(N):
    print(''.join(random.choice(A) for _ in range(random.randint(1, 4))))
