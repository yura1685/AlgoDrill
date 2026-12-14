import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 8)
W = random.choice([1, 3, 10**9])
E = []
# 1 から N へ到達できるように、まず全域木を作る
for v in range(2, N + 1):
    E.append((random.randint(1, v - 1), v, random.randint(1, W)))
for _ in range(random.randint(0, 10)):
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, W)))
random.shuffle(E)
print(N, len(E))
for u, v, w in E:
    if random.random() < 0.5:
        u, v = v, u
    print(u, v, w)
