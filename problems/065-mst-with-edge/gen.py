import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 8)
X = random.choice([3, 10**9])
# 全体がつながるように、まずランダムな木を作る（頂点番号はシャッフルし、辺の向きもランダムにする）
perm = list(range(1, N + 1))
random.shuffle(perm)
E = []
for i in range(2, N + 1):
    u, v = perm[random.randint(1, i - 1) - 1], perm[i - 1]
    if random.random() < 0.5:
        u, v = v, u
    E.append((u, v, random.randint(1, X)))
for _ in range(random.randint(0, 6)):
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, X)))
random.shuffle(E)
print(N, len(E))
for e in E:
    print(*e)
