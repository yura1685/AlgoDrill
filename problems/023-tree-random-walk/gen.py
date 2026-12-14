import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
Q = random.randint(1, 5)
lab = list(range(1, N + 1))
random.shuffle(lab)
print(N, Q)
shape = random.choice(['random', 'path', 'star'])
for v in range(2, N + 1):
    p = {'random': random.randint(1, v - 1), 'path': v - 1, 'star': 1}[shape]
    print(lab[p - 1], lab[v - 1])
for _ in range(Q):
    print(random.randint(1, N), random.randint(1, N))
