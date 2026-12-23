import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
M = random.randint(N - 1, 9)
K = random.randint(2, N)
W = random.choice([3, 10])
perm = list(range(1, N + 1))
random.shuffle(perm)
E = [(random.randrange(v), v) for v in range(1, N)]
while len(E) < M:
    E.append(tuple(random.sample(range(N), 2)))
random.shuffle(E)
print(N, M, K)
for a, b in E:
    print(perm[a], perm[b], random.randint(1, W))
