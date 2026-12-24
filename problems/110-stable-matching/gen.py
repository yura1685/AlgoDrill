import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 5)
shift = random.random() < 0.5  # 安定な配属が何通りもできやすい形
print(N)
for i in range(N):
    p = list(range(1, N + 1))
    if shift:
        p = p[i:] + p[:i]
    else:
        random.shuffle(p)
    print(*p)
for j in range(N):
    p = list(range(1, N + 1))
    if shift:
        p = p[j + 1:] + p[:j + 1]
        if random.random() < 0.3:
            a, b = random.randrange(N), random.randrange(N)
            p[a], p[b] = p[b], p[a]
    else:
        random.shuffle(p)
    print(*p)
