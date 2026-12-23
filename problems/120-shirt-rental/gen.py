import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
Q = random.randint(1, 15)
K = random.randint(1, 4)
D = random.randint(0, min(3, N - 1))
c = [0] * (N + 1)
print(N, Q, K, D)
for _ in range(Q):
    s = random.randint(1, N - D)
    if c[s] and random.random() < 0.4:
        x = -random.randint(1, c[s])
    else:
        x = random.randint(1, K * (D + 1))
    c[s] += x
    print(s, x)
