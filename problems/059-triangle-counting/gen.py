import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(3, 10)
pairs = [(u, v) for u in range(1, N + 1) for v in range(u + 1, N + 1)]
p = random.random()
E = [e for e in pairs if random.random() < p]
if not E:
    E = [pairs[0]]
random.shuffle(E)
print(N, len(E))
for u, v in E:
    print(u, v)
