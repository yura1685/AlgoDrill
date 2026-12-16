import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(2, 5)
W = random.randint(2, 5)
p = random.choice([0, 0.1, 0.25])
G = [[('#' if random.random() < p else '.') for _ in range(W)] for _ in range(H)]
G[0][0] = G[H - 1][W - 1] = '.'
print(H, W)
for row in G:
    print(''.join(row))
