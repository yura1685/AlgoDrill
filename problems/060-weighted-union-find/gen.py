import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
Q = random.randint(1, 20)
h = [random.randint(-3, 3) for _ in range(N + 1)]
print(N, Q)
for _ in range(Q):
    a, b = random.randint(1, N), random.randint(1, N)
    if random.random() < 0.6:
        d = h[b] - h[a] if random.random() < 0.8 else random.randint(-5, 5)
        print(1, a, b, d)
    else:
        print(2, a, b)
