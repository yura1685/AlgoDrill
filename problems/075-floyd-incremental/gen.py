import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
X = random.choice([5, 10**9])
E = [(random.randint(1, v - 1), v, random.randint(1, X)) for v in range(2, N + 1)]
for _ in range(random.randint(0, 4)):
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, X)))
Q = random.randint(1, 5)
print(N, len(E), Q)
for e in E:
    print(*e)
for _ in range(Q):
    a, b = random.sample(range(1, N + 1), 2)
    print(a, b, random.randint(1, X))
