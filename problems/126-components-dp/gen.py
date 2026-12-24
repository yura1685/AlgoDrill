import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
W = random.choice([N, N + 3, 12])
X = sorted(random.sample(range(W + 1), N))
p = X[:]
random.shuffle(p)
L = sum(abs(p[i] - p[i + 1]) for i in range(N - 1))  # 答えが 0 にならない L
if random.random() < 0.1:
    L = random.randint(1, 40)
print(N, L)
print(*X)
