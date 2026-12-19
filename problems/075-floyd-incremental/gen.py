import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
X = random.choice([5, 10**9])
# 最初の道路網が連結になるように、まずランダムな木を作る（頂点番号はシャッフルし、辺の向きもランダムにする）
perm = list(range(1, N + 1))
random.shuffle(perm)
E = []
for i in range(2, N + 1):
    u, v = perm[random.randint(1, i - 1) - 1], perm[i - 1]
    if random.random() < 0.5:
        u, v = v, u
    E.append((u, v, random.randint(1, X)))
for _ in range(random.randint(0, min(4, N * (N - 1) // 2 - (N - 1)))):  # M ≤ N(N-1)/2 を守る
    u, v = random.sample(range(1, N + 1), 2)
    E.append((u, v, random.randint(1, X)))
random.shuffle(E)
Q = random.randint(1, 5)
print(N, len(E), Q)
for e in E:
    print(*e)
for _ in range(Q):
    a, b = random.sample(range(1, N + 1), 2)
    print(a, b, random.randint(1, X))
