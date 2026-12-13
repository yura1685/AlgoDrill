import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
W = random.choice([1, 10, 10**9])
print(N)
shape = random.choice(['random', 'path', 'star'])
lab = list(range(1, N + 1))
random.shuffle(lab)
for v in range(2, N + 1):
    p = {'random': random.randint(1, v - 1), 'path': v - 1, 'star': 1}[shape]
    a, b = lab[p - 1], lab[v - 1]
    if random.random() < 0.5:
        a, b = b, a
    print(a, b, random.randint(1, W))
Q = random.randint(1, 6)
print(Q)
for _ in range(Q):
    k = random.randint(1, N)
    print(k, *random.sample(range(1, N + 1), k))
