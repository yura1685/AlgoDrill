import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 10)
back = random.choice([1, 3, 10])
perm = list(range(1, N + 1))
random.shuffle(perm)
E = set()
for v in range(1, N):
    E.add((random.randint(max(0, v - back), v - 1), v))
for _ in range(random.randint(0, 4)):
    a, b = sorted(random.sample(range(N), 2))
    E.add((a, b))
E = [(perm[a], perm[b]) if random.random() < 0.5 else (perm[b], perm[a]) for a, b in E]
random.shuffle(E)
Q = random.randint(1, 10)
print(N, len(E), Q)
for a, b in E:
    print(a, b)
for _ in range(Q):
    print(*random.sample(range(1, N + 1), 2))
