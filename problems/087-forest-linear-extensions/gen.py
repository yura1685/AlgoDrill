import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
# 番号を付け替えた森を作る
perm = list(range(1, N + 1))
random.shuffle(perm)
p = [0] * N
for k in range(N):
    if k > 0 and random.random() < 0.8:
        p[perm[k] - 1] = perm[random.randint(max(0, k - 3), k - 1)]
print(N)
print(*p)
