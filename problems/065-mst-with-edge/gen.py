import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 8)
X = random.choice([3, 10**9])
E = [(random.randint(1, v - 1), v, random.randint(1, X)) for v in range(2, N + 1)]
for _ in range(random.randint(0, 6)):
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, X)))
random.shuffle(E)
print(N, len(E))
for e in E:
    print(*e)
