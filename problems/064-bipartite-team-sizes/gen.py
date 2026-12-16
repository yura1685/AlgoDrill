import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
pairs = [(u, v) for u in range(1, N + 1) for v in range(u + 1, N + 1)]
p = random.choice([0.05, 0.15, 0.3])
E = [e for e in pairs if random.random() < p]
print(N, len(E))
for u, v in E:
    print(u, v)
