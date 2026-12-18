import random
import sys

random.seed(int(sys.argv[1]))
N = random.choice([random.randint(1, 6), random.randint(1, 7)])
edges = []
for v in range(2, N + 1):
    if random.random() < 0.4:
        edges.append((random.randint(1, v - 1), v))
perm = list(range(1, N + 1))
random.shuffle(perm)
edges = [tuple(sorted((perm[a - 1], perm[b - 1]))) for a, b in edges]
random.shuffle(edges)
print(N, len(edges))
for a, b in edges:
    print(a, b)
