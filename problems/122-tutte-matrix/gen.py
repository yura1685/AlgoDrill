import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
p = random.choice([0.15, 0.25, 0.5])
E = [(i, j) for i in range(1, N + 1) for j in range(i + 1, N + 1) if random.random() < p]
random.shuffle(E)
print(N, len(E))
for u, v in E:
    print(u, v)
