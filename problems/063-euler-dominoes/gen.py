import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 7)
X = random.randint(1, 4)
if random.random() < 0.7:
    # ランダムな歩道から作る（並べられる場合を多めに）
    v = random.randint(1, X)
    D = []
    for _ in range(N):
        w = random.randint(1, X)
        D.append((v, w))
        v = w
    random.shuffle(D)
else:
    D = [(random.randint(1, X), random.randint(1, X)) for _ in range(N)]
print(N)
for a, b in D:
    print(a, b)
