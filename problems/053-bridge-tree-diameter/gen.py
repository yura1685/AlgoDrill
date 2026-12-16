import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 9)
edges = [(random.randrange(v), v) for v in range(1, N)]
for _ in range(random.randint(0, N // 2)):
    edges.append(tuple(random.sample(range(N), 2)))
if random.random() < 0.3:
    edges.append(random.choice(edges))  # 多重辺
perm = list(range(1, N + 1))
random.shuffle(perm)
random.shuffle(edges)
print(N, len(edges))
for u, v in edges:
    print(perm[u], perm[v])
