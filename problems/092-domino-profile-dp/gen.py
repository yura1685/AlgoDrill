import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(1, 6)
W = random.randint(1, 6)
p = random.choice([0.0, 0.1, 0.3])
print(H, W)
for _ in range(H):
    print(''.join('#' if random.random() < p else '.' for _ in range(W)))
