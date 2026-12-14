import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
Q = random.randint(1, 20)
X = random.choice([5, 10**9])
print(N, Q)
print(*[random.randint(1, X) for _ in range(N)])
perm = list(range(1, N + 1))
random.shuffle(perm)
for v in range(1, N):
    print(perm[random.randrange(v)], perm[v])
for j in range(Q):
    if j < Q - 1 and random.random() < 0.4:
        print(1, random.randint(1, N), random.randint(1, X))
    else:
        print(2, random.randint(1, N), random.randint(1, N))
