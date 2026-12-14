import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
Q = random.randint(1, 25)
E = set()
qs = []
for _ in range(Q):
    r = random.random()
    if r < 0.4:
        u, v = sorted(random.sample(range(1, N + 1), 2))
        if (u, v) not in E:
            E.add((u, v))
            qs.append((1, *random.sample((u, v), 2)))
            continue
    if r < 0.6 and E:
        u, v = random.choice(sorted(E))
        E.remove((u, v))
        qs.append((2, *random.sample((u, v), 2)))
        continue
    qs.append((3, *random.sample(range(1, N + 1), 2)))
print(N, len(qs))
for q in qs:
    print(*q)
