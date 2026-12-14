import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
Q = random.randint(1, 10)
X = random.choice([5, 10**9])
lab = list(range(1, N + 1))
random.shuffle(lab)
print(N, Q)
print(*(random.randint(-X, X) for _ in range(N)))
for v in range(2, N + 1):
    p = random.choice([random.randint(1, v - 1), v - 1])
    print(lab[p - 1], lab[v - 1])
for _ in range(Q):
    if random.random() < 0.5:
        print(1, random.randint(1, N), random.randint(-X, X))
    else:
        print(2, random.randint(1, N), random.randint(1, N))
