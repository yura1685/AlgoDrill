import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 10)
edges = []
for v in range(1, N):
    edges.append((random.randrange(v), v))
for _ in range(random.randint(0, N)):
    u, v = random.sample(range(N), 2)
    edges.append((u, v))
perm = list(range(N))
random.shuffle(perm)
random.shuffle(edges)
print(N, len(edges))
for u, v in edges:
    print(perm[u] + 1, perm[v] + 1)
