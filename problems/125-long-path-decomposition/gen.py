import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
back = random.choice([1, 2, 4, 15])
X = random.choice([1, 3, 10])
# 番号 1 は社長のまま、ほかの番号を並べ替える
name = [1] + random.sample(range(2, N + 1), N - 1)
p = [0] * (N + 1)
for v in range(1, N):
    p[name[v]] = name[random.randint(max(0, v - back), v - 1)]
print(N)
print(*p[2:])
print(*[random.randint(1, X) for _ in range(N)])
