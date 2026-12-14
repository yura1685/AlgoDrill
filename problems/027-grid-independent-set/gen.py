import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(1, 6)
W = random.randint(1, 6)
p = random.random() * 0.6
print(H, W)
for _ in range(H):
    print(''.join('#' if random.random() < p else '.' for _ in range(W)))
